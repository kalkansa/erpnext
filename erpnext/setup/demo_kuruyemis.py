# Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt

# ruff: noqa: RUF002, RUF003
"""Kuruyemiş toptancısı için örnek veri.

Boş bir sitede çalıştırın:

    bench --site <site> execute erpnext.setup.demo_kuruyemis.setup

Kurulum sihirbazı tamamlanmamışsa önce onu çalıştırır (Türkiye, TRY, Tek Düzen
Hesap Planı), ardından şubeler, personel, ürünler, tedarikçiler, müşteriler ve
son üç aya yayılmış satın alma, üretim, satış ve muhasebe kayıtlarını oluşturur.
Tüm isimler kurgusaldır.
"""

import random

import frappe
from frappe.utils import add_days, flt, getdate, today

COMPANY = "Anadolu Kuruyemiş Toptan A.Ş."
ABBR = "AKT"
DAYS = 105

# şube, şehir, depo adı, bölge
BRANCHES = [
	("İstanbul Merkez", "İstanbul", "İstanbul Merkez Depo", "Marmara"),
	("Gaziantep Üretim Tesisi", "Gaziantep", "Gaziantep Hammadde Deposu", "Güneydoğu Anadolu"),
	("İzmir Şubesi", "İzmir", "İzmir Şube Deposu", "Ege"),
	("Ankara Şubesi", "Ankara", "Ankara Şube Deposu", "İç Anadolu"),
]
TERRITORIES = ["Marmara", "Ege", "İç Anadolu", "Güneydoğu Anadolu", "Akdeniz", "Karadeniz"]
DEPARTMENTS = ["Yönetim", "Satış", "Satın Alma", "Depo ve Lojistik", "Üretim", "Muhasebe ve Finans", "Kalite"]
CUSTOMER_GROUPS = ["Zincir Market", "Kuruyemişçi", "Otel Restoran Kafe", "Pastane ve İmalatçı", "E-Ticaret"]
SUPPLIER_GROUPS = ["Üretici ve Çiftçi", "Kooperatif", "İthalatçı", "Ambalaj Tedarikçisi", "Hizmet Sağlayıcı"]

# ad, soyad, cinsiyet, doğum, işe giriş, departman, ünvan, şube
EMPLOYEES = [
	("Mehmet", "Karadağ", "Male", "1972-03-14", "2012-01-02", "Yönetim", "Genel Müdür", 0),
	("Ayşe", "Yıldırım", "Female", "1980-07-22", "2014-03-10", "Muhasebe ve Finans", "Finans Müdürü", 0),
	("Emre", "Aksoy", "Male", "1984-11-05", "2015-06-01", "Satış", "Satış Müdürü", 0),
	("Zeynep", "Öztürk", "Female", "1990-02-18", "2018-09-03", "Satış", "Satış Temsilcisi", 0),
	("Burak", "Şahin", "Male", "1992-05-30", "2019-02-11", "Satış", "Satış Temsilcisi", 2),
	("Elif", "Çelik", "Female", "1993-09-12", "2020-08-17", "Satış", "Satış Temsilcisi", 3),
	("Hasan", "Güneş", "Male", "1978-12-01", "2013-04-15", "Satın Alma", "Satın Alma Müdürü", 1),
	("Fatma", "Arslan", "Female", "1988-04-09", "2017-01-09", "Satın Alma", "Satın Alma Uzmanı", 1),
	("Mustafa", "Demirtaş", "Male", "1975-08-27", "2012-05-07", "Üretim", "Üretim Şefi", 1),
	("İbrahim", "Koç", "Male", "1982-01-19", "2014-10-20", "Üretim", "Kavurma Ustası", 1),
	("Hatice", "Polat", "Female", "1991-06-03", "2019-11-04", "Üretim", "Paketleme Operatörü", 1),
	("Ramazan", "Kurt", "Male", "1995-10-25", "2021-03-01", "Üretim", "Paketleme Operatörü", 1),
	("Selin", "Aydın", "Female", "1989-03-08", "2018-02-05", "Kalite", "Kalite Kontrol Uzmanı", 1),
	("Osman", "Yavuz", "Male", "1979-07-16", "2013-09-02", "Depo ve Lojistik", "Depo Sorumlusu", 0),
	("Ali", "Bozkurt", "Male", "1994-12-11", "2020-01-13", "Depo ve Lojistik", "Depo Görevlisi", 0),
	("Murat", "Erdem", "Male", "1986-02-28", "2016-07-18", "Depo ve Lojistik", "Şoför", 0),
	("Deniz", "Kaplan", "Male", "1983-05-21", "2016-04-04", "Yönetim", "Şube Müdürü", 2),
	("Gül", "Tekin", "Female", "1985-09-30", "2017-06-12", "Yönetim", "Şube Müdürü", 3),
	("Cem", "Özkan", "Male", "1996-01-07", "2022-05-09", "Depo ve Lojistik", "Depo Görevlisi", 2),
	("Merve", "Acar", "Female", "1994-08-14", "2021-09-06", "Muhasebe ve Finans", "Muhasebe Uzmanı", 0),
]

# kod, ad, grup, birim, alış fiyatı, satış fiyatı
RAW = "Çiğ Kuruyemiş"
ROASTED = "Kavrulmuş Kuruyemiş"
DRIED = "Kuru Meyve"
PACKED = "Paketli Ürünler"
PACKAGING = "Ambalaj ve Sarf"
ITEMS = [
	("HM-ANTEP", "Çiğ Antep Fıstığı (Kabuklu)", RAW, "Kg", 620, 720),
	("HM-FINDIK", "Çiğ İç Fındık", RAW, "Kg", 410, 480),
	("HM-BADEM", "Çiğ İç Badem", RAW, "Kg", 390, 455),
	("HM-KAJU", "Çiğ Kaju", RAW, "Kg", 430, 500),
	("HM-YERFISTIGI", "Çiğ Yer Fıstığı", RAW, "Kg", 95, 118),
	("HM-CEVIZ", "Ceviz İçi (Kelebek)", RAW, "Kg", 360, 425),
	("HM-AYCEKIRDEGI", "Çiğ Ay Çekirdeği", RAW, "Kg", 68, 86),
	("HM-KABAKCEKIRDEGI", "Çiğ Kabak Çekirdeği", RAW, "Kg", 210, 255),
	("HM-NOHUT", "Leblebilik Nohut", RAW, "Kg", 48, 60),
	("KM-KAYISI", "Malatya Kuru Kayısı", DRIED, "Kg", 240, 295),
	("KM-INCIR", "Aydın Kuru İnciri", DRIED, "Kg", 280, 345),
	("KM-UZUM", "Çekirdeksiz Kuru Üzüm", DRIED, "Kg", 115, 145),
	("KM-HURMA", "Medine Hurması", DRIED, "Kg", 320, 395),
	("KM-DUT", "Dut Kurusu", DRIED, "Kg", 260, 325),
	("KV-ANTEP", "Kavrulmuş Tuzlu Antep Fıstığı", ROASTED, "Kg", 0, 815),
	("KV-FINDIK", "Kavrulmuş İç Fındık", ROASTED, "Kg", 0, 545),
	("KV-BADEM", "Kavrulmuş Tuzlu Badem", ROASTED, "Kg", 0, 520),
	("KV-KAJU", "Kavrulmuş Tuzlu Kaju", ROASTED, "Kg", 0, 570),
	("KV-YERFISTIGI", "Kavrulmuş Tuzlu Yer Fıstığı", ROASTED, "Kg", 0, 142),
	("KV-AYCEKIRDEGI", "Kavrulmuş Tuzlu Ay Çekirdeği", ROASTED, "Kg", 0, 108),
	("KV-KABAKCEKIRDEGI", "Kavrulmuş Kabak Çekirdeği", ROASTED, "Kg", 0, 298),
	("KV-LEBLEBI", "Sarı Leblebi", ROASTED, "Kg", 0, 84),
	("PK-KARISIK-1KG", "Lüks Karışık Kuruyemiş 1 Kg", PACKED, "Adet", 0, 525),
	("PK-KARISIK-500G", "Karışık Kuruyemiş 500 g", PACKED, "Adet", 0, 185),
	("PK-ANTEP-250G", "Antep Fıstığı 250 g Paket", PACKED, "Adet", 0, 232),
	("PK-MEYVELI-400G", "Meyveli Kokteyl 400 g", PACKED, "Adet", 0, 172),
	("AM-TUZ", "Kavurma Tuzu", PACKAGING, "Kg", 9, 0),
	("AM-POSET-1KG", "Kilitli Poşet 1 Kg", PACKAGING, "Adet", 3.2, 0),
	("AM-POSET-500G", "Kilitli Poşet 500 g", PACKAGING, "Adet", 2.4, 0),
	("AM-POSET-250G", "Kilitli Poşet 250 g", PACKAGING, "Adet", 1.9, 0),
	("AM-KOLI", "Oluklu Mukavva Koli", PACKAGING, "Adet", 14, 0),
]

# mamul: (parti miktarı, [(hammadde, miktar)])
BOMS = {
	"KV-ANTEP": (100, [("HM-ANTEP", 104), ("AM-TUZ", 2)]),
	"KV-FINDIK": (100, [("HM-FINDIK", 106)]),
	"KV-BADEM": (100, [("HM-BADEM", 105), ("AM-TUZ", 1.5)]),
	"KV-KAJU": (100, [("HM-KAJU", 104), ("AM-TUZ", 1.5)]),
	"KV-YERFISTIGI": (100, [("HM-YERFISTIGI", 108), ("AM-TUZ", 2)]),
	"KV-AYCEKIRDEGI": (100, [("HM-AYCEKIRDEGI", 107), ("AM-TUZ", 3)]),
	"KV-KABAKCEKIRDEGI": (100, [("HM-KABAKCEKIRDEGI", 106), ("AM-TUZ", 1)]),
	"KV-LEBLEBI": (100, [("HM-NOHUT", 118)]),
	"PK-KARISIK-1KG": (
		100,
		[
			("KV-ANTEP", 20),
			("KV-FINDIK", 25),
			("KV-BADEM", 20),
			("KV-KAJU", 20),
			("KV-LEBLEBI", 15),
			("AM-POSET-1KG", 100),
			("AM-KOLI", 10),
		],
	),
	"PK-KARISIK-500G": (
		200,
		[
			("KV-YERFISTIGI", 40),
			("KV-LEBLEBI", 30),
			("KV-AYCEKIRDEGI", 15),
			("KV-FINDIK", 10),
			("KV-KABAKCEKIRDEGI", 5),
			("AM-POSET-500G", 200),
			("AM-KOLI", 10),
		],
	),
	"PK-ANTEP-250G": (200, [("KV-ANTEP", 50), ("AM-POSET-250G", 200), ("AM-KOLI", 5)]),
	"PK-MEYVELI-400G": (
		200,
		[
			("KM-UZUM", 30),
			("KM-KAYISI", 20),
			("KV-BADEM", 15),
			("KV-FINDIK", 15),
			("AM-POSET-500G", 200),
			("AM-KOLI", 10),
		],
	),
}

# ad, grup, şehir, sattığı ürünler
SUPPLIERS = [
	("Barak Fıstık Üreticileri Birliği", "Kooperatif", "Gaziantep", ["HM-ANTEP"]),
	("Karadeniz Fındık Tarım Satış Kooperatifi", "Kooperatif", "Giresun", ["HM-FINDIK"]),
	("Datça Badem Bahçeleri Ltd. Şti.", "Üretici ve Çiftçi", "Muğla", ["HM-BADEM", "HM-CEVIZ"]),
	("Ufuk Dış Ticaret A.Ş.", "İthalatçı", "Mersin", ["HM-KAJU", "KM-HURMA"]),
	(
		"Çukurova Yağlı Tohumlar San. Tic.",
		"Üretici ve Çiftçi",
		"Osmaniye",
		["HM-YERFISTIGI", "HM-AYCEKIRDEGI"],
	),
	(
		"Nevşehir Çerezlik Kabak Üreticileri",
		"Üretici ve Çiftçi",
		"Nevşehir",
		["HM-KABAKCEKIRDEGI", "HM-NOHUT"],
	),
	("Battalgazi Kayısı Tarım Ürünleri", "Üretici ve Çiftçi", "Malatya", ["KM-KAYISI", "KM-DUT"]),
	("Büyük Menderes İncir ve Üzüm A.Ş.", "Üretici ve Çiftçi", "Aydın", ["KM-INCIR", "KM-UZUM"]),
	(
		"Marmara Ambalaj Sanayi Ltd. Şti.",
		"Ambalaj Tedarikçisi",
		"Kocaeli",
		["AM-POSET-1KG", "AM-POSET-500G", "AM-POSET-250G", "AM-KOLI", "AM-TUZ"],
	),
]

# ad, grup, şehir, bölge
CUSTOMERS = [
	("Bereket Marketler Zinciri A.Ş.", "Zincir Market", "İstanbul", "Marmara"),
	("Güneş Gross Market Ltd. Şti.", "Zincir Market", "Bursa", "Marmara"),
	("Ege Yıldızı Süpermarketleri", "Zincir Market", "İzmir", "Ege"),
	("Başkent Halk Marketleri A.Ş.", "Zincir Market", "Ankara", "İç Anadolu"),
	("Kadıköy Çarşı Kuruyemiş", "Kuruyemişçi", "İstanbul", "Marmara"),
	("Tarihi Eminönü Kuruyemişçisi", "Kuruyemişçi", "İstanbul", "Marmara"),
	("Kemeraltı Çerez Evi", "Kuruyemişçi", "İzmir", "Ege"),
	("Ulus Kuruyemiş Pazarı", "Kuruyemişçi", "Ankara", "İç Anadolu"),
	("Konyaaltı Çerez Dünyası", "Kuruyemişçi", "Antalya", "Akdeniz"),
	("Boğaz Manzara Otelleri A.Ş.", "Otel Restoran Kafe", "İstanbul", "Marmara"),
	("Kordon Kafe ve Restoran İşletmeleri", "Otel Restoran Kafe", "İzmir", "Ege"),
	("Hacıbaba Baklava ve Tatlı İmalatı", "Pastane ve İmalatçı", "Gaziantep", "Güneydoğu Anadolu"),
	("Saray Pastaneleri Gıda San.", "Pastane ve İmalatçı", "Ankara", "İç Anadolu"),
	("Tatlı Düşler Çikolata Atölyesi", "Pastane ve İmalatçı", "İstanbul", "Marmara"),
	("Çerezkapında Elektronik Ticaret A.Ş.", "E-Ticaret", "İstanbul", "Marmara"),
	("Trabzon Sahil Kuruyemiş", "Kuruyemişçi", "Trabzon", "Karadeniz"),
]

HOLIDAYS = [
	("01-01", "Yılbaşı"),
	("04-23", "Ulusal Egemenlik ve Çocuk Bayramı"),
	("05-01", "Emek ve Dayanışma Günü"),
	("05-19", "Atatürk'ü Anma, Gençlik ve Spor Bayramı"),
	("07-15", "Demokrasi ve Millî Birlik Günü"),
	("08-30", "Zafer Bayramı"),
	("10-29", "Cumhuriyet Bayramı"),
]


def setup():
	frappe.flags.mute_emails = True
	run_setup_wizard()
	frappe.set_user("Administrator")
	if frappe.db.exists("Customer", CUSTOMERS[0][0]):
		print("Örnek veri zaten yüklü.")
		return

	random.seed(20260101)
	ctx = frappe._dict(day_seq={})
	setup_accounts(ctx)
	setup_organisation(ctx)
	setup_items(ctx)
	setup_parties(ctx)
	setup_manufacturing(ctx)
	frappe.db.commit()

	run_timeline(ctx)
	setup_crm_support_projects(ctx)
	frappe.db.commit()
	print_summary()


def run_setup_wizard():
	if frappe.db.exists("Company", COMPANY):
		return
	from frappe.desk.page.setup_wizard.setup_wizard import setup_complete

	year = getdate().year
	setup_complete(
		{
			"language": "Türkçe",
			"country": "Türkiye",
			"timezone": "Europe/Istanbul",
			"currency": "TRY",
			"full_name": "Demo Yönetici",
			"email": "yonetici@anadolukuruyemis.example",
			"password": frappe.generate_hash(length=16),
			"company_name": COMPANY,
			"company_abbr": ABBR,
			"chart_of_accounts": "Turkey - Chart of Accounts",
			"fy_start_date": f"{year}-01-01",
			"fy_end_date": f"{year}-12-31",
		}
	)
	frappe.db.commit()


def acc(name):
	return f"{name} - {ABBR}"


def make_account(number, name, parent_number, account_type=None):
	parent = frappe.db.get_value(
		"Account", {"company": COMPANY, "account_number": parent_number, "is_group": 1}, "name"
	) or frappe.db.get_value(
		"Account", {"company": COMPANY, "name": ["like", f"{parent_number} - %"]}, "name"
	)
	existing = frappe.db.get_value("Account", {"company": COMPANY, "account_number": number}, "name")
	if existing:
		return existing
	doc = frappe.get_doc(
		{
			"doctype": "Account",
			"company": COMPANY,
			"account_name": name,
			"account_number": number,
			"parent_account": parent,
			"account_type": account_type,
			"account_currency": "TRY",
		}
	)
	doc.insert()
	return doc.name


def setup_accounts(ctx):
	a = ctx.accounts = frappe._dict()
	a.bank = make_account("102.01", "ZİRAAT BANKASI TL HESABI", "102", "Bank")
	a.raw = make_account("150.01", "İLK MADDE VE MALZEME", "150", "Stock")
	a.wip = make_account("151.01", "YARI MAMULLER ÜRETİM", "151", "Stock")
	a.finished = make_account("152.01", "MAMULLER", "152", "Stock")
	a.goods = make_account("153.01", "TİCARİ MALLAR", "153", "Stock")
	a.srbnb = make_account("329.01", "FATURASI BEKLENEN MAL ALIMLARI", "329", "Stock Received But Not Billed")
	a.payroll = make_account("335.01", "PERSONELE BORÇLAR", "335")
	a.capital = make_account("500.01", "SERMAYE", "500", "Equity")
	a.income = make_account("600.01", "YURT İÇİ SATIŞLAR", "600", "Income Account")
	a.cogs = make_account("621.01", "SATILAN TİCARİ MALLAR MALİYETİ", "621", "Cost of Goods Sold")
	a.production = make_account("730.01", "GENEL ÜRETİM GİDERLERİ", "730", "Expense Account")
	a.freight = make_account("760.01", "NAKLİYE VE DAĞITIM GİDERLERİ", "760", "Expense Account")
	a.salary = make_account("770.01", "PERSONEL ÜCRET GİDERLERİ", "770", "Expense Account")
	a.rent = make_account("770.02", "KİRA GİDERLERİ", "770", "Expense Account")
	a.utilities = make_account("770.03", "ELEKTRİK SU DOĞALGAZ GİDERLERİ", "770", "Expense Account")
	a.cash = acc("100.01 - TL KASA")
	a.payable = acc("320.01 - SATICILAR TRY")
	a.vat_in = {
		1: acc("191.01.03 - % 1'LİK İNDİRİLECEK KDV"),
		20: acc("191.01.04 - % 20'LİK İNDİRİLECEK KDV"),
	}
	a.vat_out = {1: acc("391.01.03 - % 1 HESAPLANAN KDV")}
	frappe.db.set_value("Account", a.payable, "account_type", "Payable")

	frappe.db.set_value(
		"Company",
		COMPANY,
		{
			"default_bank_account": a.bank,
			"default_cash_account": a.cash,
			"default_payable_account": a.payable,
			"default_income_account": a.income,
			"default_expense_account": a.cogs,
			"stock_received_but_not_billed": a.srbnb,
			"default_inventory_account": a.goods,
			"default_operating_cost_account": a.production,
		},
	)
	for mode, account in (("Wire Transfer", a.bank), ("Cash", a.cash), ("Cheque", a.bank)):
		doc = frappe.get_doc("Mode of Payment", mode)
		if not any(row.company == COMPANY for row in doc.accounts):
			doc.append("accounts", {"company": COMPANY, "default_account": account})
			doc.save()

	if not frappe.db.exists("Bank", "Ziraat Bankası"):
		frappe.get_doc({"doctype": "Bank", "bank_name": "Ziraat Bankası"}).insert()
	frappe.get_doc(
		{
			"doctype": "Bank Account",
			"account_name": "Ziraat Bankası Ticari Hesap",
			"bank": "Ziraat Bankası",
			"account": a.bank,
			"is_company_account": 1,
			"company": COMPANY,
			"is_default": 1,
		}
	).insert()

	for title, doctype, accounts in (
		("KDV %1", "Sales Taxes and Charges Template", a.vat_out),
		("KDV %1", "Purchase Taxes and Charges Template", a.vat_in),
		("KDV %20", "Purchase Taxes and Charges Template", a.vat_in),
	):
		rate = int(title.split("%")[1])
		row = {
			"charge_type": "On Net Total",
			"account_head": accounts[rate],
			"description": title,
			"rate": rate,
		}
		if doctype.startswith("Purchase"):
			row.update({"category": "Total", "add_deduct_tax": "Add"})
		frappe.get_doc(
			{"doctype": doctype, "title": title, "company": COMPANY, "is_default": rate == 1, "taxes": [row]}
		).insert()
	ctx.sales_tax = acc("KDV %1")
	ctx.purchase_tax = {1: acc("KDV %1"), 20: acc("KDV %20")}


def ensure(doctype, name, **fields):
	if frappe.db.exists(doctype, name):
		return name
	return frappe.get_doc({"doctype": doctype, **fields}).insert().name


def setup_organisation(ctx):
	year = getdate().year
	holiday_list = frappe.get_doc(
		{
			"doctype": "Holiday List",
			"holiday_list_name": f"Türkiye Resmî Tatiller {year}",
			"from_date": f"{year}-01-01",
			"to_date": f"{year}-12-31",
			"weekly_off": "Sunday",
			"holidays": [{"holiday_date": f"{year}-{d}", "description": text} for d, text in HOLIDAYS],
		}
	)
	holiday_list.get_weekly_off_dates()
	holiday_list.insert()
	frappe.db.set_value("Company", COMPANY, "default_holiday_list", holiday_list.name)

	frappe.db.set_value("Territory", "Türkiye", "is_group", 1)
	for territory in TERRITORIES:
		ensure("Territory", territory, territory_name=territory, parent_territory="Türkiye")
	for group in CUSTOMER_GROUPS:
		ensure(
			"Customer Group", group, customer_group_name=group, parent_customer_group="All Customer Groups"
		)
	for group in SUPPLIER_GROUPS:
		ensure(
			"Supplier Group", group, supplier_group_name=group, parent_supplier_group="All Supplier Groups"
		)
	for department in DEPARTMENTS:
		ensure(
			"Department",
			acc(department),
			department_name=department,
			company=COMPANY,
			parent_department="All Departments",
		)
	for designation in sorted({row[6] for row in EMPLOYEES}):
		ensure("Designation", designation, designation_name=designation)

	# kurulumla gelen İngilizce depoları Türkçeleştir
	a = ctx.accounts
	ctx.wh = frappe._dict()
	for key, old, new, account in (
		("fg", "Finished Goods", "Gaziantep Mamul Deposu", a.finished),
		("wip", "Work In Progress", "Gaziantep Üretim Sahası", a.wip),
		("transit", "Goods In Transit", "Yoldaki Mallar", a.goods),
		("central", "Stores", BRANCHES[0][2], a.goods),
	):
		if frappe.db.exists("Warehouse", acc(old)):
			frappe.db.set_value("Warehouse", acc(old), {"warehouse_name": new, "account": account})
			frappe.rename_doc("Warehouse", acc(old), acc(new), force=True)
		ctx.wh[key] = acc(new)
	root = frappe.db.get_value(
		"Warehouse", {"company": COMPANY, "is_group": 1, "parent_warehouse": ["is", "not set"]}
	)
	ctx.branch_wh = {}
	for branch, city, warehouse, _territory in BRANCHES:
		ensure("Branch", branch, branch=branch)
		ctx.branch_wh[branch] = ensure(
			"Warehouse",
			acc(warehouse),
			warehouse_name=warehouse,
			company=COMPANY,
			parent_warehouse=root,
			city=city,
			account=a.raw if "Hammadde" in warehouse else a.goods,
		)
	ctx.wh.raw = ctx.branch_wh[BRANCHES[1][0]]
	ctx.sales_wh = {
		"Marmara": ctx.wh.central,
		"Ege": ctx.branch_wh[BRANCHES[2][0]],
		"İç Anadolu": ctx.branch_wh[BRANCHES[3][0]],
	}

	ctx.employees = []
	manager = None
	for first, last, gender, birth, joined, department, designation, branch in EMPLOYEES:
		doc = frappe.get_doc(
			{
				"doctype": "Employee",
				"first_name": first,
				"last_name": last,
				"gender": gender,
				"date_of_birth": birth,
				"date_of_joining": joined,
				"company": COMPANY,
				"status": "Active",
				"department": acc(department),
				"designation": designation,
				"branch": BRANCHES[branch][0],
				"holiday_list": holiday_list.name,
				"reports_to": manager,
				"cell_number": f"0532 555 {random.randint(10, 99)} {random.randint(10, 99)}",
				"company_email": f"{slug(first)}.{slug(last)}@anadolukuruyemis.example",
			}
		).insert()
		manager = manager or doc.name
		ctx.employees.append(doc)

	sales_root = frappe.db.get_value(
		"Sales Person", {"is_group": 1, "parent_sales_person": ["is", "not set"]}
	)
	ctx.sales_person = {}
	for employee in ctx.employees:
		if employee.designation == "Satış Temsilcisi":
			territory = BRANCHES[[b[0] for b in BRANCHES].index(employee.branch)][3]
			ctx.sales_person[territory] = (
				frappe.get_doc(
					{
						"doctype": "Sales Person",
						"sales_person_name": employee.employee_name,
						"parent_sales_person": sales_root,
						"employee": employee.name,
						"enabled": 1,
					}
				)
				.insert()
				.name
			)


def slug(text):
	table = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
	return text.translate(table).lower()


def setup_items(ctx):
	for uom in ("Adet",):
		ensure("UOM", uom, uom_name=uom, must_be_whole_number=1)
	for group in (RAW, ROASTED, DRIED, PACKED, PACKAGING):
		ensure("Item Group", group, item_group_name=group, parent_item_group="All Item Groups")

	ctx.buy, ctx.sell, ctx.uom = {}, {}, {}
	for code, name, group, uom, buy, sell in ITEMS:
		warehouse = ctx.wh.raw if group in (RAW, PACKAGING) else ctx.wh.fg
		if group == DRIED:
			warehouse = ctx.wh.central
		frappe.get_doc(
			{
				"doctype": "Item",
				"item_code": code,
				"item_name": name,
				"description": name,
				"item_group": group,
				"stock_uom": uom,
				"is_stock_item": 1,
				"is_purchase_item": int(bool(buy)),
				"is_sales_item": int(bool(sell)),
				"include_item_in_manufacturing": 1,
				"valuation_rate": buy or None,
				"shelf_life_in_days": 365 if group != PACKAGING else 0,
				"country_of_origin": "Türkiye",
				"item_defaults": [{"company": COMPANY, "default_warehouse": warehouse}],
			}
		).insert()
		ctx.uom[code] = uom
		for price_list, rate, store in (
			("Standard Buying", buy, ctx.buy),
			("Standard Selling", sell, ctx.sell),
		):
			if rate:
				store[code] = rate
				frappe.get_doc(
					{
						"doctype": "Item Price",
						"item_code": code,
						"price_list": price_list,
						"price_list_rate": rate,
					}
				).insert()


def add_address(party_type, party, city, index):
	streets = [
		"Atatürk Cad.",
		"Cumhuriyet Cad.",
		"İstasyon Cad.",
		"Sanayi Sitesi",
		"Hal Kompleksi",
		"Çarşı Sok.",
	]
	frappe.get_doc(
		{
			"doctype": "Address",
			"address_title": party,
			"address_type": "Billing",
			"address_line1": f"{streets[index % len(streets)]} No: {10 + index * 3}",
			"city": city,
			"country": "Türkiye",
			"is_primary_address": 1,
			"is_shipping_address": 1,
			"links": [{"link_doctype": party_type, "link_name": party}],
		}
	).insert()


def add_contact(party_type, party, index):
	first = ["Ahmet", "Sevgi", "Kemal", "Nur", "Tolga", "Esra", "Yusuf", "Derya"][index % 8]
	last = ["Bulut", "Kaya", "Toprak", "Ateş", "Yılmaz", "Soylu", "Uçar", "Sezer"][(index * 3) % 8]
	frappe.get_doc(
		{
			"doctype": "Contact",
			"first_name": first,
			"last_name": last,
			"is_primary_contact": 1,
			"phone_nos": [{"phone": f"0212 555 {10 + index:02d} {20 + index:02d}", "is_primary_phone": 1}],
			"links": [{"link_doctype": party_type, "link_name": party}],
		}
	).insert()


def setup_parties(ctx):
	ctx.suppliers, ctx.customers = [], []
	for index, (name, group, city, items) in enumerate(SUPPLIERS):
		frappe.get_doc(
			{
				"doctype": "Supplier",
				"supplier_name": name,
				"supplier_group": group,
				"supplier_type": "Company",
				"country": "Türkiye",
				"default_currency": "TRY",
			}
		).insert()
		add_address("Supplier", name, city, index)
		add_contact("Supplier", name, index)
		ctx.suppliers.append(frappe._dict(name=name, codes=items))

	for index, (name, group, city, territory) in enumerate(CUSTOMERS):
		frappe.get_doc(
			{
				"doctype": "Customer",
				"customer_name": name,
				"customer_group": group,
				"customer_type": "Company",
				"territory": territory,
				"default_currency": "TRY",
				"default_price_list": "Standard Selling",
			}
		).insert()
		add_address("Customer", name, city, index + 20)
		add_contact("Customer", name, index + 3)
		ctx.customers.append(frappe._dict(name=name, group=group, territory=territory))


def setup_manufacturing(ctx):
	frappe.db.set_single_value("Manufacturing Settings", "material_consumption", 0)
	for workstation, rate in (("Kavurma Fırını 1", 850), ("Kavurma Fırını 2", 850), ("Paketleme Hattı", 600)):
		ensure(
			"Workstation",
			workstation,
			workstation_name=workstation,
			hour_rate_electricity=rate,
			production_capacity=1,
		)
	for operation, workstation in (
		("Ayıklama ve Eleme", None),
		("Kavurma", "Kavurma Fırını 1"),
		("Tuzlama", "Kavurma Fırını 2"),
		("Paketleme", "Paketleme Hattı"),
	):
		if not frappe.db.exists("Operation", operation):
			frappe.get_doc(
				{
					"doctype": "Operation",
					"__newname": operation,
					"workstation": workstation,
					"description": operation,
				}
			).insert()

	ctx.boms = {}
	for item, (qty, rows) in BOMS.items():
		bom = frappe.get_doc(
			{
				"doctype": "BOM",
				"item": item,
				"company": COMPANY,
				"quantity": qty,
				"currency": "TRY",
				"is_active": 1,
				"is_default": 1,
				"rm_cost_as_per": "Price List",
				"buying_price_list": "Standard Buying",
				"items": [
					{"item_code": code, "qty": amount, "uom": ctx.uom[code], "stock_uom": ctx.uom[code]}
					for code, amount in rows
				],
			}
		)
		bom.insert()
		bom.submit()
		ctx.boms[item] = frappe._dict(name=bom.name, qty=qty, rows=rows)


# --- hareketler ---------------------------------------------------------


def stamp(ctx, doc, date, field="posting_date"):
	"""Aynı gün içindeki belgeleri saat sırasına diz."""
	seq = ctx.day_seq.get(date, 0) + 1
	ctx.day_seq[date] = seq
	doc.set(field, date)
	if doc.meta.has_field("set_posting_time"):
		doc.set_posting_time = 1
		doc.posting_time = f"{8 + seq // 12:02d}:{(seq % 12) * 5:02d}:00"


def stock(item, warehouse):
	from erpnext.stock.utils import get_latest_stock_qty

	return flt(get_latest_stock_qty(item, warehouse))


def run_timeline(ctx):
	end = getdate(today())
	start = max(add_days(end, -DAYS), getdate(f"{end.year}-01-02"))
	ctx.open_bills, ctx.open_invoices, ctx.pending_receipts = [], [], []

	journal(ctx, start, ctx.accounts.bank, ctx.accounts.capital, 30000000, "Sermaye taahhüdünün ödenmesi")
	for supplier in ctx.suppliers:
		purchase(ctx, start, supplier, scale=2.2)
	frappe.db.commit()

	day, counter = add_days(start, 1), 0
	while day <= end:
		if day.weekday() != 6:
			counter += 1
			for due, name in [entry for entry in ctx.pending_receipts if entry[0] <= day]:
				ctx.pending_receipts.remove((due, name))
				receive(ctx, day, name)
			if counter % 6 == 0:
				for supplier in random.sample(ctx.suppliers, 3):
					purchase(ctx, day, supplier)
			if counter % 2 == 0:
				produce(ctx, day, final=add_days(day, 6) > end)
			if counter % 7 == 3:
				transfer(ctx, day)
			for _ in range(random.randint(2, 5)):
				sell(ctx, day, final=add_days(day, 4) > end)
			settle(ctx, day)
			if add_days(day, 1).month != day.month or day == end:
				month_end(ctx, day)
			frappe.db.commit()
		day = add_days(day, 1)


def journal(ctx, date, debit, credit, amount, remark):
	doc = frappe.get_doc(
		{
			"doctype": "Journal Entry",
			"voucher_type": "Journal Entry",
			"company": COMPANY,
			"posting_date": date,
			"user_remark": remark,
			"accounts": [
				{"account": debit, "debit_in_account_currency": amount},
				{"account": credit, "credit_in_account_currency": amount},
			],
		}
	)
	if (
		frappe.db.get_value("Account", credit, "account_type") == "Bank"
		or frappe.db.get_value("Account", debit, "account_type") == "Bank"
	):
		doc.voucher_type = "Bank Entry"
		doc.cheque_no = f"EFT-{getdate(date):%y%m%d}-{random.randint(1, 9999):04d}"
		doc.cheque_date = date
	doc.insert()
	doc.submit()


def month_end(ctx, date):
	a = ctx.accounts
	journal(
		ctx,
		date,
		a.salary,
		a.bank,
		610000 + random.randint(0, 30) * 1000,
		f"{date.strftime('%m/%Y')} personel maaş ödemeleri",
	)
	journal(ctx, date, a.rent, a.bank, 185000, f"{date.strftime('%m/%Y')} depo ve şube kiraları")
	journal(
		ctx,
		date,
		a.utilities,
		a.bank,
		62000 + random.randint(0, 20) * 1000,
		f"{date.strftime('%m/%Y')} elektrik, su ve doğalgaz",
	)
	journal(
		ctx,
		date,
		a.freight,
		a.bank,
		115000 + random.randint(0, 40) * 1000,
		f"{date.strftime('%m/%Y')} nakliye hizmet bedeli",
	)


def purchase(ctx, date, supplier, scale=1.0):
	packaging = supplier.codes[0].startswith("AM-")
	rows = []
	for code in supplier.codes:
		base = 3000 if code.startswith("AM-POSET") else 600 if code.startswith("AM-") else 1500
		if code in ("HM-YERFISTIGI", "HM-AYCEKIRDEGI", "HM-NOHUT"):
			base = 2400
		qty = round(base * scale * random.uniform(0.8, 1.3), -2)
		warehouse = ctx.wh.central if code.startswith("KM-") else ctx.wh.raw
		rows.append(
			{
				"item_code": code,
				"qty": qty,
				"rate": round(ctx.buy[code] * random.uniform(0.96, 1.05), 2),
				"warehouse": warehouse,
				"schedule_date": add_days(date, 3),
			}
		)
	po = frappe.get_doc(
		{
			"doctype": "Purchase Order",
			"company": COMPANY,
			"supplier": supplier.name,
			"transaction_date": date,
			"schedule_date": add_days(date, 3),
			"currency": "TRY",
			"buying_price_list": "Standard Buying",
			"taxes_and_charges": ctx.purchase_tax[20 if packaging else 1],
			"items": rows,
		}
	)
	set_taxes(po)
	po.insert()
	po.submit()
	if scale == 1.0:
		# mal üç gün sonra teslim alınır; teslim tarihi gelmeyenler açık sipariş kalır
		ctx.pending_receipts.append((add_days(getdate(date), 3), po.name))
	else:
		receive(ctx, date, po.name)


def receive(ctx, date, purchase_order):
	from erpnext.buying.doctype.purchase_order.mapper import make_purchase_receipt
	from erpnext.stock.doctype.purchase_receipt.mapper import make_purchase_invoice

	receipt = make_purchase_receipt(purchase_order)
	stamp(ctx, receipt, date)
	receipt.insert()
	receipt.submit()

	bill_date = receipt.posting_date
	invoice = make_purchase_invoice(receipt.name)
	stamp(ctx, invoice, bill_date)
	invoice.bill_no = f"FTR{getdate(bill_date).year}{random.randint(1, 99999):05d}"
	invoice.bill_date = bill_date
	invoice.due_date = add_days(bill_date, 30)
	invoice.insert()
	invoice.submit()
	ctx.open_bills.append((add_days(getdate(bill_date), random.randint(18, 32)), invoice.name))


def set_taxes(doc):
	from erpnext.controllers.accounts_controller import get_taxes_and_charges

	master = (
		"Sales Taxes and Charges Template"
		if doc.doctype in SELLING
		else "Purchase Taxes and Charges Template"
	)
	doc.set("taxes", [])
	for row in get_taxes_and_charges(master, doc.taxes_and_charges):
		doc.append("taxes", row)


SELLING = ("Quotation", "Sales Order", "Delivery Note", "Sales Invoice")


def produce(ctx, date, final=False):
	from erpnext.manufacturing.doctype.work_order.mapper import make_stock_entry

	roasted = [code for code in BOMS if code.startswith("KV-")]
	packed = [code for code in BOMS if code.startswith("PK-")]
	# en düşük stoklu ürünlere öncelik ver
	targets = [
		*sorted(roasted, key=lambda code: stock(code, ctx.wh.fg))[:2],
		min(packed, key=lambda code: stock(code, ctx.wh.fg)),
	]
	for item in targets:
		bom = ctx.boms[item]
		batches = random.choice([4, 6, 8]) if item.startswith("KV-") else random.choice([2, 3])
		qty = bom.qty * batches
		source = {code: (ctx.wh.raw if code[:2] in ("HM", "AM") else ctx.wh.fg) for code, _ in bom.rows}
		if any(code.startswith("KM-") for code in source):
			source.update({code: ctx.wh.central for code in source if code.startswith("KM-")})
		if any(stock(code, source[code]) < amount * batches for code, amount in bom.rows):
			continue
		order = frappe.get_doc(
			{
				"doctype": "Work Order",
				"company": COMPANY,
				"production_item": item,
				"bom_no": bom.name,
				"qty": qty,
				"wip_warehouse": ctx.wh.wip,
				"fg_warehouse": ctx.wh.fg,
				"planned_start_date": f"{date} 08:00:00",
				"expected_delivery_date": add_days(date, 1),
				"use_multi_level_bom": 0,
			}
		)
		order.insert()
		for row in order.required_items:
			row.source_warehouse = source[row.item_code]
		order.save()
		order.submit()
		if final and item == targets[-1]:
			continue  # planlanmış ama başlanmamış iş emri

		transfer_entry = frappe.get_doc(
			make_stock_entry(order.name, "Material Transfer for Manufacture", qty)
		)
		stamp(ctx, transfer_entry, date)
		transfer_entry.insert()
		transfer_entry.submit()
		if final:
			continue  # üretimi süren iş emri

		manufacture = frappe.get_doc(make_stock_entry(order.name, "Manufacture", qty))
		stamp(ctx, manufacture, date)
		manufacture.insert()
		manufacture.submit()


def transfer(ctx, date):
	"""Mamulleri Gaziantep'ten satış depolarına sevk et."""
	sellable = [code for code in ctx.sell if code[:2] in ("KV", "PK")]
	for target, share in (
		(ctx.wh.central, 0.45),
		(ctx.sales_wh["Ege"], 0.2),
		(ctx.sales_wh["İç Anadolu"], 0.2),
	):
		rows = []
		for code in sellable:
			qty = int(stock(code, ctx.wh.fg) * share / 10) * 10
			if qty > 0:
				rows.append({"item_code": code, "qty": qty, "s_warehouse": ctx.wh.fg, "t_warehouse": target})
		if not rows:
			continue
		entry = frappe.get_doc(
			{
				"doctype": "Stock Entry",
				"company": COMPANY,
				"stock_entry_type": "Material Transfer",
				"purpose": "Material Transfer",
				"remarks": "Şubeler arası mamul sevkiyatı",
				"items": rows,
			}
		)
		stamp(ctx, entry, date)
		entry.insert()
		entry.submit()
	# kuru meyve ve çiğ ürünleri de şubelere dağıt
	for source, prefix in ((ctx.wh.central, "KM"), (ctx.wh.raw, "HM")):
		for target in (ctx.sales_wh["Ege"], ctx.sales_wh["İç Anadolu"]) + (
			(ctx.wh.central,) if prefix == "HM" else ()
		):
			rows = []
			for code in [c for c in ctx.sell if c.startswith(prefix)]:
				qty = int(stock(code, source) * 0.08 / 10) * 10
				if qty > 0:
					rows.append({"item_code": code, "qty": qty, "s_warehouse": source, "t_warehouse": target})
			if rows:
				entry = frappe.get_doc(
					{
						"doctype": "Stock Entry",
						"company": COMPANY,
						"stock_entry_type": "Material Transfer",
						"purpose": "Material Transfer",
						"remarks": "Şubeler arası ürün sevkiyatı",
						"items": rows,
					}
				)
				stamp(ctx, entry, date)
				entry.insert()
				entry.submit()


def sell(ctx, date, final=False):
	from erpnext.selling.doctype.quotation.mapper import make_sales_order
	from erpnext.selling.doctype.sales_order.mapper import make_delivery_note
	from erpnext.stock.doctype.delivery_note.mapper import make_sales_invoice

	customer = random.choice(ctx.customers)
	warehouse = ctx.sales_wh.get(customer.territory, ctx.wh.central)
	big = customer.group in ("Zincir Market", "E-Ticaret")
	pool = [code for code in ctx.sell if stock(code, warehouse) > 20]
	if customer.group == "Pastane ve İmalatçı":
		pool = [code for code in pool if code[:2] in ("HM", "KM", "KV")]
	if len(pool) < 2:
		return
	rows = []
	for code in random.sample(pool, min(len(pool), random.randint(2, 6))):
		available = stock(code, warehouse)
		qty = min(int(available * 0.35), random.choice([250, 400, 600, 1000] if big else [50, 100, 150, 250]))
		if qty < 5:
			continue
		rows.append(
			{
				"item_code": code,
				"qty": qty,
				"rate": round(ctx.sell[code] * (0.94 if big else random.uniform(0.98, 1.03)), 2),
				"warehouse": warehouse,
				"delivery_date": add_days(date, 2),
			}
		)
	if not rows:
		return
	common = {
		"company": COMPANY,
		"currency": "TRY",
		"selling_price_list": "Standard Selling",
		"taxes_and_charges": ctx.sales_tax,
	}
	person = ctx.sales_person.get(customer.territory) or ctx.sales_person.get("Marmara")

	if random.random() < 0.3:
		convert = not final and random.random() < 0.7
		quotation = frappe.get_doc(
			{
				"doctype": "Quotation",
				"quotation_to": "Customer",
				"party_name": customer.name,
				"transaction_date": date,
				# siparişe dönen teklif, dönüştürme anında hâlâ geçerli olmalı
				"valid_till": add_days(today(), 7) if convert else add_days(date, 15),
				"items": rows,
				**common,
			}
		)
		set_taxes(quotation)
		quotation.insert()
		quotation.submit()
		if not convert:
			return  # açık kalan teklif
		order = make_sales_order(quotation.name)
		order.transaction_date = date
		order.delivery_date = add_days(date, 2)
		for row in order.items:
			row.delivery_date = add_days(date, 2)
			row.warehouse = warehouse
	else:
		order = frappe.get_doc(
			{
				"doctype": "Sales Order",
				"customer": customer.name,
				"transaction_date": date,
				"delivery_date": add_days(date, 2),
				"set_warehouse": warehouse,
				"items": rows,
				**common,
			}
		)
		set_taxes(order)
	if person:
		order.set("sales_team", [{"sales_person": person, "allocated_percentage": 100}])
	order.insert()
	order.submit()
	if final and random.random() < 0.6:
		return  # teslim edilmeyi bekleyen sipariş

	note = make_delivery_note(order.name)
	stamp(ctx, note, date)
	note.insert()
	note.submit()

	invoice = make_sales_invoice(note.name)
	stamp(ctx, invoice, date)
	invoice.due_date = add_days(date, 30 if big else 14)
	invoice.insert()
	invoice.submit()
	ctx.open_invoices.append((add_days(getdate(date), random.randint(7, 35 if big else 18)), invoice.name))


def settle(ctx, date):
	from erpnext.accounts.doctype.payment_entry.payment_entry import get_payment_entry

	for doctype, queue in (("Purchase Invoice", ctx.open_bills), ("Sales Invoice", ctx.open_invoices)):
		for due, name in [entry for entry in queue if entry[0] <= date]:
			queue.remove((due, name))
			payment = get_payment_entry(doctype, name, bank_account=ctx.accounts.bank)
			payment.posting_date = date
			payment.mode_of_payment = "Wire Transfer"
			payment.reference_no = f"EFT-{date:%y%m%d}-{random.randint(1, 9999):04d}"
			payment.reference_date = date
			payment.insert()
			payment.submit()


def setup_crm_support_projects(ctx):
	from erpnext.crm.doctype.lead.mapper import make_opportunity

	date = getdate(today())
	leads = [
		("Serkan", "Altın", "Altın Fırın Unlu Mamuller", "Konya", "Website"),
		("Pınar", "Duman", "Mavi Kıyı Butik Otel", "Muğla", "Referans"),
		("Okan", "Tunç", "Tunç Şarküteri ve Gurme", "Eskişehir", "Fuar"),
		("Aylin", "Çınar", "Çınaraltı Kahve Dükkânları", "İstanbul", "Website"),
		("Volkan", "Demir", "Anadolu Lezzet İhracat", "Mersin", "Soğuk Arama"),
		("Sibel", "Ergin", "Ergin Organik Market", "Antalya", "Fuar"),
	]
	for index, (first, last, company_name, city, _source) in enumerate(leads):
		lead = frappe.get_doc(
			{
				"doctype": "Lead",
				"first_name": first,
				"last_name": last,
				"company_name": company_name,
				"company": COMPANY,
				"city": city,
				"country": "Türkiye",
				"status": "Lead",
				"email_id": f"{slug(first)}.{slug(last)}@{slug(company_name).split()[0]}.example",
				"mobile_no": f"0533 555 {30 + index:02d} {40 + index:02d}",
			}
		).insert()
		if index < 4:
			opportunity = make_opportunity(lead.name)
			opportunity.transaction_date = add_days(date, -index * 6)
			opportunity.opportunity_amount = 150000 + index * 85000
			opportunity.insert()

	issues = [
		("Teslim edilen kolide eksik ürün", ctx.customers[0].name),
		("Fatura vadesinin güncellenmesi talebi", ctx.customers[4].name),
		("Kavrulmuş fındık partisinde nem şikâyeti", ctx.customers[12].name),
	]
	for subject, customer in issues:
		frappe.get_doc(
			{
				"doctype": "Issue",
				"subject": subject,
				"customer": customer,
				"company": COMPANY,
				"raised_by": "destek@anadolukuruyemis.example",
			}
		).insert()

	project = frappe.get_doc(
		{
			"doctype": "Project",
			"project_name": "Yeni Paketleme Hattı Kurulumu",
			"company": COMPANY,
			"expected_start_date": add_days(date, -30),
			"expected_end_date": add_days(date, 60),
			"estimated_costing": 4800000,
		}
	).insert()
	tasks = [
		("Makine tedarikçisi seçimi", "Completed", -30, -18),
		("Tesis içi yerleşim planı", "Completed", -20, -8),
		("Elektrik ve basınçlı hava altyapısı", "Working", -7, 10),
		("Makine montajı ve devreye alma", "Open", 11, 40),
		("Operatör eğitimi ve deneme üretimi", "Open", 41, 60),
	]
	for subject, status, begin, finish in tasks:
		frappe.get_doc(
			{
				"doctype": "Task",
				"subject": subject,
				"project": project.name,
				"status": status,
				"exp_start_date": add_days(date, begin),
				"exp_end_date": add_days(date, finish),
				"completed_on": add_days(date, finish) if status == "Completed" else None,
			}
		).insert()

	# açık malzeme talepleri
	for code, qty in (("HM-KAJU", 1200), ("AM-KOLI", 800)):
		request = frappe.get_doc(
			{
				"doctype": "Material Request",
				"material_request_type": "Purchase",
				"company": COMPANY,
				"transaction_date": date,
				"schedule_date": add_days(date, 7),
				"items": [
					{
						"item_code": code,
						"qty": qty,
						"schedule_date": add_days(date, 7),
						"warehouse": ctx.wh.raw,
					}
				],
			}
		)
		request.insert()
		request.submit()


def print_summary():
	doctypes = [
		"Branch", "Warehouse", "Employee", "Item", "BOM", "Supplier", "Customer", "Purchase Order",
		"Purchase Receipt", "Purchase Invoice", "Work Order", "Stock Entry", "Quotation", "Sales Order",
		"Delivery Note", "Sales Invoice", "Payment Entry", "Journal Entry", "Lead", "Opportunity", "Issue",
		"Project", "Task", "Material Request",
	]  # fmt: skip
	for doctype in doctypes:
		print(f"{doctype:20} {frappe.db.count(doctype)}")
