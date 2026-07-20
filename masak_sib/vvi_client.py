"""
SAS Viya Visual Investigator (VVI) REST istemcisi.

VVI'dan canlı case verisi çeker ve SibRaporu (form A–H) modeline eşler.

DİKKAT: VVI REST endpoint yolları ve JSON alan adları KURULUMA ÖZELDİR
(data model tasarımına bağlı). developer.sas.com/rest-apis (Visual
Investigator) dokümanına göre _ENDPOINTS ve *_FIELD eşlemelerini kendi
data model'ine göre güncelle. Auth: SASLogon OAuth.
"""

from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal
from typing import Any

import requests

from .models import (
    BildirimBilgisi, GercekKisi, Hesap, HesapSahibi, SibRaporu, SupheliIslem,
    TuzelKisi, Yukumlu,
)
from .reference_tables import (
    BildirimAciliyeti, BildirimKategorisi, GercekKisiBaglanti, HesapTuru, TerorOrgutuTuru, YeniVeyaEk,
    IslemCesidi, IslemDurumu, IslemKanali, IslemTuru, SupheKategorisi,
)

# --- Kuruluma özel: VVI data model'ine göre güncelle -------------------------
_ENDPOINTS = {
    "token": "/SASLogon/oauth/token",
    "case": "/svi-datahub/objects/case/{case_id}",
    "case_parties": "/svi-datahub/objects/case/{case_id}/parties",
    "case_transactions": "/svi-datahub/objects/case/{case_id}/transactions",
    "case_accounts": "/svi-datahub/objects/case/{case_id}/accounts",
}


class VVIClient:
    def __init__(self, base_url, client_id, client_secret,
                 username=None, password=None, verify_ssl=True):
        self.base_url = base_url.rstrip("/")
        self._client_id = client_id
        self._client_secret = client_secret
        self._username = username
        self._password = password
        self._verify = verify_ssl
        self._token = None
        self._session = requests.Session()

    def authenticate(self):
        url = self.base_url + _ENDPOINTS["token"]
        data = ({"grant_type": "password", "username": self._username,
                 "password": self._password}
                if self._username and self._password
                else {"grant_type": "client_credentials"})
        r = self._session.post(url, data=data,
                               auth=(self._client_id, self._client_secret),
                               headers={"Accept": "application/json"},
                               verify=self._verify, timeout=30)
        r.raise_for_status()
        self._token = r.json()["access_token"]

    def _get(self, path, **fmt):
        if not self._token:
            self.authenticate()
        url = self.base_url + path.format(**fmt)
        hdr = {"Authorization": f"Bearer {self._token}",
               "Accept": "application/json"}
        r = self._session.get(url, headers=hdr, verify=self._verify, timeout=30)
        if r.status_code == 401:
            self.authenticate()
            hdr["Authorization"] = f"Bearer {self._token}"
            r = self._session.get(url, headers=hdr, verify=self._verify, timeout=30)
        r.raise_for_status()
        return r.json()

    def fetch_case_raw(self, case_id):
        return {
            "case": self._get(_ENDPOINTS["case"], case_id=case_id),
            "parties": self._get(_ENDPOINTS["case_parties"], case_id=case_id),
            "transactions": self._get(_ENDPOINTS["case_transactions"], case_id=case_id),
            "accounts": self._get(_ENDPOINTS["case_accounts"], case_id=case_id),
        }


def _items(node):
    if isinstance(node, dict):
        return node.get("items", [])
    return node or []


def _pdate(v):
    return datetime.fromisoformat(v).date() if v else None


# --- ham VVI JSON -> SibRaporu ----------------------------------------------
# Alan adlarini kendi VVI data model'ine gore duzenle.
def map_case_to_rapor(raw, banka_unvani, eft_kodu, vvi_base_url=None):
    case = raw["case"]
    case_id = str(case.get("id"))

    gercek = [_map_gercek(p) for p in _items(raw.get("parties"))
              if p.get("partyType", "individual") == "individual"]
    tuzel = [_map_tuzel(p) for p in _items(raw.get("parties"))
             if p.get("partyType") == "organization"]
    islemler = [_map_islem(t) for t in _items(raw.get("transactions"))]
    hesaplar = [_map_hesap(h) for h in _items(raw.get("accounts"))]

    kategoriler = [SupheKategorisi(c) for c in case.get("suspicionCategories", [])
                   if c in SupheKategorisi._value2member_map_] or [SupheKategorisi.SK_17]

    return SibRaporu(
        yukumlu=Yukumlu(banka_unvani=banka_unvani, eft_kodu=eft_kodu),
        bildirim=BildirimBilgisi(
            yukumlu_referans_no=case_id,
            bildirim_kategorisi=BildirimKategorisi(
                case.get("reportCategory", BildirimKategorisi.AKLAMA.value)),
            teror_orgutu_turu=(TerorOrgutuTuru(case["terrorOrgType"])
                               if case.get("terrorOrgType") else None),
            aciliyet=BildirimAciliyeti(
                case.get("urgency", BildirimAciliyeti.NORMAL.value)),
            onceki_referans_no=case.get("previousRef"),
            yeni_veya_ek=(YeniVeyaEk.EK if case.get("previousRef")
                          else YeniVeyaEk.YENI),
        ),
        gercek_kisiler=gercek,
        tuzel_kisiler=tuzel,
        supheli_islemler=islemler,
        hesaplar=hesaplar,
        suphe_kategorileri=kategoriler[:3],
        aciklama=case.get("narrative", "").ljust(100),
        vvi_case_url=(f"{vvi_base_url}/SASVisualInvestigator/#/case/{case_id}"
                      if vvi_base_url else None),
    )


def _map_gercek(p):
    return GercekKisi(
        baglanti=GercekKisiBaglanti(p.get("role", GercekKisiBaglanti.KENDISI_ADINA.value)),
        kimlik_sahte_mi=p.get("fakeIdentity", False),
        magdur_mu=p.get("isVictim", False),
        ad=p.get("firstName"), soyad=p.get("lastName"),
        tckn=p.get("nationalId"), vergi_kimlik_no=p.get("taxId"),
        yabanci_kimlik_no=p.get("foreignIdOrPassport"),
        uyruk=p.get("nationality", "Türkiye"),
        adres=p.get("address"), dogum_tarihi=_pdate(p.get("birthDate")),
        telefon=p.get("phone"), eposta=p.get("email"),
        is_meslek=p.get("occupation"), musteri_no=p.get("customerId"),
    )


def _map_tuzel(p):
    from .reference_tables import KurulusNevi, TuzelKisiBaglanti
    return TuzelKisi(
        baglanti=TuzelKisiBaglanti(p.get("role", TuzelKisiBaglanti.ADINA_ISLEM_YAPILAN.value)),
        belge_sahte_mi=p.get("fakeIdentity", False),
        magdur_mu=p.get("isVictim", False),
        kurulus_nevi=KurulusNevi(p.get("orgType", KurulusNevi.TICARET_SICILI.value)),
        unvan=p.get("legalName", "-"),
        vergi_kimlik_no=p.get("taxId"), sicil_no=p.get("registryNo"),
        kuruldugu_ulke=p.get("country"), adres=p.get("address"),
        faaliyet_konusu=p.get("businessLine"),
    )


def _map_islem(t):
    turler = [IslemTuru(x) for x in t.get("types", []) if x in IslemTuru._value2member_map_]
    kanallar = [IslemKanali(x) for x in t.get("channels", []) if x in IslemKanali._value2member_map_]
    return SupheliIslem(
        durum=IslemDurumu(t.get("status", IslemDurumu.GERCEKLESMIS.value)),
        cesit=IslemCesidi(t.get("kind", IslemCesidi.TEK.value)),
        baslangic_tarihi=_pdate(t.get("startDate")) or date.today(),
        bitis_tarihi=_pdate(t.get("endDate")),
        hesaba_bagli_mi=t.get("accountLinked", True),
        para_birimi=t.get("currency", "TRY"),
        tutar=Decimal(str(t.get("amount", "0"))),
        tutar_tp=Decimal(str(t.get("amountTRY", t.get("amount", "0")))),
        islem_turleri=turler or [IslemTuru.DIGER],
        islem_kanallari=kanallar,
        ip=t.get("ip"), port=t.get("port"),
        islem_yeri=t.get("location"), islem_aciklamasi=t.get("description"),
    )


def _map_hesap(h):
    return Hesap(
        hesap_turu=HesapTuru(h.get("accountType", HesapTuru.HT_01.value)),
        sahis_firmasi_hesabi=h.get("soleProprietor", False),
        bulundugu_ulke=h.get("country", "Türkiye"),
        bulundugu_kurulus=h.get("institution"),
        bulundugu_sube=h.get("branch"),
        hesap_no=h.get("accountNo"), iban=h.get("iban"),
        acilis_tarihi=_pdate(h.get("openDate")),
        son_islem_tarihi=_pdate(h.get("lastTxnDate")),
        bakiye=Decimal(str(h["balance"])) if h.get("balance") is not None else None,
        para_birimi=h.get("currency", "TRY"),
        hesap_sahipleri=[HesapSahibi(
            tckn=o.get("nationalId"), vergi_no=o.get("taxId"),
            ad_soyad_unvan=o.get("name")) for o in h.get("owners", [])],
    )
