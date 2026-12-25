#!/usr/bin/env python3
"""CDA Plays statik site üretici. Çıktı: bu klasör (index.html, en/..)."""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
EMAIL = "CdaPlays61@gmail.com"
APPSTORE = "https://apps.apple.com/app/id6851017119"
PLAY = "https://play.google.com/store/apps/details?id=com.cdaplays.kuzeyinesintisi"

L = {
    "tr": {
        "lang": "tr", "pre": "", "other": "en/", "other_label": "English",
        "nav": [("", "Ana sayfa"), ("destek.html", "Destek"), ("gizlilik.html", "Gizlilik")],
        "foot": [("gizlilik.html", "Gizlilik politikası"), ("veri-silme.html", "Veri silme"), ("destek.html", "Destek")],
        "rights": "© 2026 CDA Plays · Oktay Ayar",
    },
    "en": {
        "lang": "en", "pre": "../", "other": "../", "other_label": "Türkçe",
        "nav": [("", "Home"), ("support.html", "Support"), ("privacy.html", "Privacy")],
        "foot": [("privacy.html", "Privacy policy"), ("data-deletion.html", "Data deletion"), ("support.html", "Support")],
        "rights": "© 2026 CDA Plays · Oktay Ayar",
    },
}


def page(lang, path, title, desc, body, alt):
    c = L[lang]
    base = "" if lang == "tr" else "en/"
    nav = "".join(f'<a href="{h or "./"}"{' class="home"' if not h else ""}>{t}</a>' for h, t in c["nav"])
    foot = "".join(f'<a href="{h}">{t}</a>' for h, t in c["foot"])
    other = c["pre"] + ("" if lang == "en" else "en/") + alt
    html = f"""<!DOCTYPE html>
<html lang="{c['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{c['pre']}img/favicon.png">
<link rel="apple-touch-icon" href="{c['pre']}img/apple-touch-icon.png">
<link rel="alternate" hreflang="tr" href="https://cdaplays.com/{alt if lang=='en' else path}">
<link rel="alternate" hreflang="en" href="https://cdaplays.com/en/{path if lang=='en' else alt}">
<link rel="stylesheet" href="{c['pre']}style.css">
</head>
<body>
<header class="top"><div class="in">
<a class="brand" href="./"><img src="{c['pre']}img/cda-logo-96.png" alt="" width="40" height="40"><span class="wm"><b>CDA</b><i>Plays</i></span></a>
<nav>{nav}<a class="lang" href="{other}">{c['other_label']}</a></nav>
</div></header>
<main>
{body}
</main>
<footer><div class="in"><div>{foot}</div><div>{c['rights']} · <a href="mailto:{EMAIL}">{EMAIL}</a></div></div></footer>
</body>
</html>
"""
    out = os.path.join(ROOT, base, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)


def stores(lang):
    a, g = ("App Store'dan indir", "Google Play'den edin") if lang == "tr" else ("Download on the App Store", "Get it on Google Play")
    return (f'<div class="stores"><a class="btn" href="{APPSTORE}">{a}</a>'
            f'<a class="btn" href="{PLAY}">▶ {g}</a></div>')


# ---------------- Ana sayfa ----------------
SHOTS = [("akcaabat", "Akçaabat"), ("eminonu", "Eminönü"), ("haliliye", "Haliliye"), ("odunpazari", "Odunpazarı")]

def home(lang):
    p = L[lang]["pre"]
    if lang == "tr":
        h1, lead = "Kuzeyin Esintisi", "Ali Usta ile Trabzon'dan yola çık, Türkiye'yi il il dolaş; her yörenin lezzetlerini pişir, servis et, dükkânını büyüt. Ücretsiz, internetsiz oynanır."
        feats = [("81 il hedefi", "Şu an 41 il ve 400'ü aşkın durak açık; yeni iller düzenli ekleniyor. Her ilçede o yörenin gerçek yemekleri."),
                 ("Her yörenin pişirme düzeni", "Ocak, fırın, sac, ızgara, tencere ve tava; her ilde kendine has bir mutfak."),
                 ("Ali Usta'nın sohbeti", "Karadeniz ağzıyla konuşan Ali Usta ve yöre ağzıyla konuşan müşteriler.")]
        intro = "CDA Plays, Türkiye'nin yöresel kültürünü konu alan mobil oyunlar geliştirir."
    else:
        h1, lead = "Kuzeyin Esintisi", "Set off from Trabzon with Ali Usta and travel Turkey province by province: cook and serve each region's dishes and grow your restaurant. Free to play, works offline."
        feats = [("All 81 provinces ahead", "41 provinces and 400+ stops are open today, with new provinces added regularly. Each stop serves its region's real dishes."),
                 ("Every region's own kitchen", "Stove, oven, griddle, grill, pot and pan: each province cooks its own way."),
                 ("Ali Usta's banter", "Ali Usta talks in his Black Sea dialect; customers speak the way their region does.")]
        intro = "CDA Plays makes mobile games about Turkey's regional culture."
    shots = "".join(f'<figure><img src="{p}img/ss-{f}.webp" alt="{n}" loading="lazy" width="1434" height="660"><figcaption>{n}</figcaption></figure>' for f, n in SHOTS)
    fe = "".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a, b in feats)
    body = f"""<section class="hero"><img src="{p}img/kuzeyin-logo.webp" alt="Kuzeyin Esintisi" width="200" height="200">
<div><p style="margin:0 0 6px;color:#6b5d4f;font-size:15px">{intro}</p><h1>{h1}</h1><p>{lead}</p>{stores(lang)}</div></section>
<section class="shots">{shots}</section>
<section class="feat">{fe}</section>"""
    title = "CDA Plays – Kuzeyin Esintisi"
    page(lang, "index.html", title, lead, body, "index.html")


# ---------------- Gizlilik ----------------
PRIV_TR = f"""<article class="doc"><h1>Kuzeyin Esintisi gizlilik politikası</h1>
<p class="meta">Geliştirici: CDA Plays (Oktay Ayar) · Yürürlük tarihi: 17 Aralık 2026 · Son güncelleme: 25 Aralık 2026</p>
<div class="card"><strong>Kısaca:</strong> Kuzeyin Esintisi'nde hesap açmanız gerekmez. Adınızı, e-postanızı ya da telefon numaranızı istemeyiz. Oyun ilerlemeniz yalnızca cihazınızda saklanır. Oyunda reklam gösteren Google AdMob ve satın almaları yürüten Google Play ile Apple App Store, kendi hizmetleri için bazı cihaz bilgilerini işler.</div>
<h2>1. Kim sorumlu</h2>
<p>Bu politika, CDA Plays adıyla Google Play'de ve App Store'da yayınlanan "Kuzeyin Esintisi" oyunu için geçerlidir. Veri sorumlusu Oktay Ayar'dır (CDA Plays). Sorularınız için: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>2. Cihazınızda saklanan bilgiler</h2>
<p>Oyun; açtığınız durakları, kazandığınız yıldızları, Akçe miktarını, aldığınız yükseltmeleri ve ses ayarlarınızı cihazınızın yerel depolamasında saklar. Bu bilgiler bize ya da başka bir sunucuya gönderilmez. Oyunu kaldırdığınızda ya da Ayarlar'dan "İlerlemeyi sıfırla"yı seçtiğinizde silinir.</p>
<h2>3. Reklamlar (Google AdMob)</h2>
<p>Oyun, isteğe bağlı ödüllü reklamlar gösterir: gün sonunda "Reklam izle, kazancı 2 katına çıkar" düğmesine bastığınızda bir reklam açılır. Reklamlar Google AdMob tarafından sunulur. AdMob, reklam göstermek, reklamların performansını ölçmek ve kötüye kullanımı önlemek için şu bilgileri işleyebilir:</p>
<ul><li>Reklam kimliği ve uygulama grubu kimliği gibi cihaz tanımlayıcıları,</li><li>IP adresi ve bundan çıkarılan yaklaşık konum,</li><li>Cihaz modeli, işletim sistemi sürümü, dil gibi teknik bilgiler,</li><li>Reklamlarla etkileşim bilgileri (gösterim, tıklama) ve hata/tanılama bilgileri.</li></ul>
<p>Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre'deki kullanıcılardan, kişiselleştirilmiş reklamlar için oyun ilk açıldığında Google'ın onay formuyla izin istenir. Android'de reklam kimliğinizi cihazınızın Ayarlar → Google → Reklamlar bölümünden sıfırlayabilir ya da silebilirsiniz. iOS'ta oyun uygulama izleme izni istemez ve reklam tanımlayıcısını (IDFA) kullanmaz. AdMob'un verileri nasıl kullandığı için: <a href="https://policies.google.com/technologies/partner-sites?hl=tr">policies.google.com/technologies/partner-sites</a> ve Google Gizlilik Politikası: <a href="https://policies.google.com/privacy?hl=tr">policies.google.com/privacy</a></p>
<h2>4. Uygulama içi satın almalar (Google Play ve App Store)</h2>
<p>Akçe keseleri, Ali Usta paketi ve Karadeniz gardırobu, Android'de Google Play Faturalandırma, iOS'ta Apple App Store sistemiyle satılır. Ödeme bilgileriniz (kart, hesap) Google ya da Apple tarafından işlenir; biz bunlara erişemeyiz. Oyun yalnızca satın almanın başarılı olduğunu ve satın alma kimliğini alır, böylece aldığınız ürünü size verebilir ve "Satın alımları geri yükle" ile yeniden tanıyabilir. Bu bilgiler de bizim bir sunucumuza gönderilmez.</p>
<h2>5. İl oylaması</h2>
<p>İl seçim ekranında "Sıradaki il hangisi olsun?" sorusuna oy verirseniz, seçtiğiniz il adı isimsiz olarak bir Google Formu'na gönderilir. Bu gönderimde adınız, e-postanız, reklam kimliğiniz ya da cihazınızı tanıtan başka bir bilgi yer almaz; yalnızca il adı kaydedilir. Form, Google'ın sunucularında tutulur ve Google tarafından teknik olarak bağlantı bilgileri (ör. IP adresi) işlenebilir.</p>
<h2>6. Bilgileri kimlerle paylaşıyoruz</h2>
<p>Kendimiz hiçbir kişisel veri toplamadığımız için kimseyle paylaşmıyor ve satmıyoruz. Yukarıda anlatılan bilgiler, ilgili hizmeti sunan Google (AdMob, Google Play) ve Apple (App Store) tarafından doğrudan işlenir. Bu bilgiler cihazla bu hizmetler arasında şifreli bağlantıyla (HTTPS) iletilir.</p>
<h2>7. Çocuklar</h2>
<p>Oyun 13 yaş ve üzeri kullanıcılar için tasarlanmıştır. 13 yaşından küçük çocuklardan bilerek kişisel veri toplamayız. Bir çocuğun oyunu kullanırken bilgi paylaştığını düşünüyorsanız bize yazın.</p>
<h2>8. Haklarınız</h2>
<p>6698 sayılı Kişisel Verilerin Korunması Kanunu ve ilgili diğer mevzuat kapsamındaki haklarınızı kullanmak (bilgi almak, düzeltme ya da silme istemek gibi) için <a href="mailto:{EMAIL}">{EMAIL}</a> adresine yazabilirsiniz. Bizde sizinle ilişkilendirilebilecek bir kayıt bulunmadığı için, cihazınızdaki ilerlemeyi siz oyundan silebilirsiniz. Google'ın ve Apple'ın işlediği veriler için hesabınızın gizlilik ayarlarını kullanabilirsiniz.</p>
<h2>9. Değişiklikler</h2>
<p>Bu politikayı güncellersek yeni metni bu sayfada yayınlar ve tarihini değiştiririz. Önemli değişiklikleri oyun içinde de duyururuz.</p>
<h2>10. İletişim</h2>
<p>CDA Plays · Oktay Ayar<br>E-posta: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>11. Veri silme</h2>
<p>Ayrıntılar için <a href="veri-silme.html">veri silme sayfasına</a> bakın.</p></article>"""

PRIV_EN = f"""<article class="doc"><h1>Kuzeyin Esintisi privacy policy</h1>
<p class="meta">Developer: CDA Plays (Oktay Ayar) · Effective: 17 December 2026 · Last updated: 25 December 2026</p>
<p>This is an English version of the Turkish policy; if they differ, the Turkish text prevails.</p>
<div class="card"><strong>In short:</strong> Kuzeyin Esintisi requires no account. We don't ask for your name, email or phone number. Your game progress is stored only on your device. Google AdMob, which shows ads in the game, and Google Play and the Apple App Store, which process purchases, handle some device information for their own services.</div>
<h2>1. Who is responsible</h2>
<p>This policy covers the game "Kuzeyin Esintisi" published by CDA Plays on Google Play and the App Store. The data controller is Oktay Ayar (CDA Plays). Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>2. Information stored on your device</h2>
<p>The game stores the stops you unlocked, stars earned, your in-game currency (Akçe), upgrades and sound settings in your device's local storage. This information is not sent to us or to any other server. It is deleted when you uninstall the game or choose "İlerlemeyi sıfırla" (Reset progress) in Settings.</p>
<h2>3. Advertising (Google AdMob)</h2>
<p>The game shows optional rewarded ads: an ad opens when you tap "watch an ad, double your earnings" at the end of a day. Ads are served by Google AdMob, which may process the following to show ads, measure their performance and prevent abuse:</p>
<ul><li>device identifiers such as the advertising ID and app set ID,</li><li>IP address and the approximate location derived from it,</li><li>technical information such as device model, OS version and language,</li><li>ad interaction data (impressions, clicks) and error/diagnostic data.</li></ul>
<p>Users in the EEA, the UK and Switzerland are asked for consent to personalised ads through Google's consent form when the game first opens. On Android you can reset or delete your advertising ID in Settings → Google → Ads. On iOS the game does not request app tracking permission and does not use the advertising identifier (IDFA). How AdMob uses data: <a href="https://policies.google.com/technologies/partner-sites">policies.google.com/technologies/partner-sites</a>; Google Privacy Policy: <a href="https://policies.google.com/privacy">policies.google.com/privacy</a></p>
<h2>4. In-app purchases (Google Play and App Store)</h2>
<p>Akçe packs, the Ali Usta pack and the Black Sea wardrobe are sold through Google Play Billing on Android and the Apple App Store on iOS. Your payment details are handled by Google or Apple; we cannot access them. The game only receives confirmation that a purchase succeeded and its purchase ID, so it can deliver the item and recognise it again through "Restore purchases". This information is not sent to any server of ours.</p>
<h2>5. Province vote</h2>
<p>If you vote on "Which province next?" on the province screen, the name of the province you chose is sent anonymously to a Google Form. It contains no name, email, advertising ID or other information identifying your device; only the province name is recorded. The form is stored on Google's servers, and Google may technically process connection data such as your IP address.</p>
<h2>6. Sharing</h2>
<p>We collect no personal data ourselves, so we neither share nor sell any. The information described above is processed directly by Google (AdMob, Google Play) and Apple (App Store), which provide those services, over encrypted (HTTPS) connections.</p>
<h2>7. Children</h2>
<p>The game is designed for users aged 13 and over. We do not knowingly collect personal data from children under 13. If you believe a child has shared information while using the game, please contact us.</p>
<h2>8. Your rights</h2>
<p>To exercise your rights under Turkish Personal Data Protection Law No. 6698 and other applicable law (such as access, correction or deletion), write to <a href="mailto:{EMAIL}">{EMAIL}</a>. We hold no records linked to you; you can delete your progress yourself in the game. For data processed by Google and Apple, use your account's privacy settings.</p>
<h2>9. Changes</h2>
<p>If we update this policy, we will publish the new text on this page and update its date. Significant changes will also be announced in the game.</p>
<h2>10. Contact</h2>
<p>CDA Plays · Oktay Ayar<br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>11. Data deletion</h2>
<p>See the <a href="data-deletion.html">data deletion page</a>.</p></article>"""

DEL_TR = f"""<article class="doc"><h1>Veri silme</h1>
<p class="meta">Kuzeyin Esintisi · CDA Plays</p>
<p>Kuzeyin Esintisi'nde hesap olmadığı için sunucularımızda sizinle ilişkilendirilmiş bir veri tutulmaz.</p>
<h2>Oyun ilerlemesini silmek</h2>
<ul><li>Oyunda <strong>Ayarlar → İlerlemeyi sıfırla</strong>'yı seçin, ya da</li><li>oyunu cihazınızdan kaldırın.</li></ul>
<h2>Başka bir silme talebi</h2>
<p><a href="mailto:{EMAIL}?subject=Veri%20silme%20talebi">{EMAIL}</a> adresine "Veri silme talebi" konulu bir e-posta gönderin. Talebiniz en geç 30 gün içinde yanıtlanır.</p>
<h2>Google ve Apple'ın işlediği veriler</h2>
<p>AdMob ve Google Play kapsamındaki veriler için <a href="https://myaccount.google.com">myaccount.google.com</a>, App Store kapsamındaki veriler için Apple Kimliği hesabınızın gizlilik ayarlarını kullanın.</p></article>"""

DEL_EN = f"""<article class="doc"><h1>Data deletion</h1>
<p class="meta">Kuzeyin Esintisi · CDA Plays</p>
<p>Kuzeyin Esintisi has no accounts, so we keep no data linked to you on any server.</p>
<h2>Deleting your game progress</h2>
<ul><li>In the game, choose <strong>Ayarlar (Settings) → İlerlemeyi sıfırla (Reset progress)</strong>, or</li><li>uninstall the game from your device.</li></ul>
<h2>Any other deletion request</h2>
<p>Email <a href="mailto:{EMAIL}?subject=Data%20deletion%20request">{EMAIL}</a> with the subject "Data deletion request". We reply within 30 days.</p>
<h2>Data processed by Google and Apple</h2>
<p>For AdMob and Google Play data use <a href="https://myaccount.google.com">myaccount.google.com</a>; for App Store data use your Apple Account privacy settings.</p></article>"""

SUP_TR = f"""<article class="doc"><h1>Destek</h1>
<p class="meta">Kuzeyin Esintisi · CDA Plays</p>
<div class="card">Soru, öneri ya da hata bildirimi için: <a href="mailto:{EMAIL}?subject=Kuzeyin%20Esintisi%20destek">{EMAIL}</a><br>Cihaz modelinizi ve oyunda hangi ilde olduğunuzu yazarsanız daha hızlı yardımcı oluruz.</div>
<h2>Satın aldığım ürün görünmüyor</h2>
<p>Ana ekranda <strong>Mağaza → Satın alımları geri yükle</strong>'ye dokunun. Ali Usta paketi ve Karadeniz gardırobu aynı mağaza hesabıyla geri gelir. Akçe keseleri tüketilebilir ürünlerdir; bir kez kullanıldıktan sonra geri yüklenmez.</p>
<h2>İlerlemem kayboldu</h2>
<p>İlerleme cihazınızda saklanır. Oyunu silmek ya da cihazı sıfırlamak ilerlemeyi siler. Oyun, ilerlemenin bir yedeğini cihazda ayrıca tutar ve kayıt boş görünürse açılışta geri yüklemeyi dener.</p>
<h2>Reklam izle düğmesi çalışmıyor</h2>
<p>Ödüllü reklamlar internet bağlantısı ister ve bazen o an gösterilecek reklam olmayabilir. Biraz sonra tekrar deneyin.</p>
<h2>Oyundan nasıl çıkarım?</h2>
<p>Android'de Ayarlar'daki "Oyundan çık" düğmesini kullanabilirsiniz. iPhone ve iPad'de ana ekrana dönmeniz yeterli; ilerlemeniz kaydedilir.</p>
<h2>Yeni il ne zaman gelecek?</h2>
<p>Yeni iller düzenli olarak ekleniyor. İl seçim ekranındaki oylamayla sıradaki ili siz de seçebilirsiniz.</p></article>"""

SUP_EN = f"""<article class="doc"><h1>Support</h1>
<p class="meta">Kuzeyin Esintisi · CDA Plays</p>
<div class="card">Questions, suggestions or bug reports: <a href="mailto:{EMAIL}?subject=Kuzeyin%20Esintisi%20support">{EMAIL}</a><br>Including your device model and the province you are playing helps us answer faster.</div>
<h2>A purchase is missing</h2>
<p>On the main screen tap <strong>Mağaza (Shop) → Satın alımları geri yükle (Restore purchases)</strong>. The Ali Usta pack and the Black Sea wardrobe come back with the same store account. Akçe packs are consumable and are not restored after use.</p>
<h2>My progress is gone</h2>
<p>Progress is stored on your device. Deleting the game or resetting the device removes it. The game also keeps a separate backup on the device and tries to restore it on launch if the save looks empty.</p>
<h2>The "watch an ad" button doesn't work</h2>
<p>Rewarded ads need an internet connection, and sometimes no ad is available at that moment. Please try again a little later.</p>
<h2>How do I quit the game?</h2>
<p>On Android use "Oyundan çık" (Quit) in Settings. On iPhone and iPad just go back to the Home Screen; your progress is saved.</p>
<h2>When is the next province coming?</h2>
<p>New provinces are added regularly. You can help choose the next one in the vote on the province screen.</p></article>"""

home("tr"); home("en")
page("tr", "gizlilik.html", "Gizlilik politikası – Kuzeyin Esintisi", "Kuzeyin Esintisi gizlilik politikası", PRIV_TR, "privacy.html")
page("en", "privacy.html", "Privacy policy – Kuzeyin Esintisi", "Kuzeyin Esintisi privacy policy", PRIV_EN, "gizlilik.html")
page("tr", "veri-silme.html", "Veri silme – Kuzeyin Esintisi", "Kuzeyin Esintisi veri silme", DEL_TR, "data-deletion.html")
page("en", "data-deletion.html", "Data deletion – Kuzeyin Esintisi", "Kuzeyin Esintisi data deletion", DEL_EN, "veri-silme.html")
page("tr", "destek.html", "Destek – Kuzeyin Esintisi", "Kuzeyin Esintisi destek", SUP_TR, "support.html")
page("en", "support.html", "Support – Kuzeyin Esintisi", "Kuzeyin Esintisi support", SUP_EN, "destek.html")
open(os.path.join(ROOT, "CNAME"), "w").write("cdaplays.com\n")
print("ok")
