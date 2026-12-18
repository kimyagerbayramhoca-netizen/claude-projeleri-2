{
  const $ = (s, k = document) => k.querySelector(s);
  const $$ = (s, k = document) => [...k.querySelectorAll(s)];
  const kok = document.documentElement;

  // yazı boyu (tarayıcıda hatırlanır)
  let olcek = 1;
  try { olcek = parseFloat(localStorage.getItem("ik-olcek")) || 1; } catch (e) {}
  const olcekle = (d) => {
    olcek = Math.min(1.6, Math.max(0.8, Math.round((olcek + d) * 10) / 10));
    kok.style.setProperty("--olcek", olcek);
    try { localStorage.setItem("ik-olcek", olcek); } catch (e) {}
  };
  olcekle(0);
  $("#kucult").addEventListener("click", () => olcekle(-0.1));
  $("#buyut").addEventListener("click", () => olcekle(0.1));

  // içindekiler çekmecesi
  const nav = $("#icindekiler"), menu = $("#menu");
  const cekmece = (ac) => { nav.classList.toggle("acik", ac); menu.setAttribute("aria-expanded", ac); };
  menu.addEventListener("click", () => cekmece(!nav.classList.contains("acik")));
  nav.addEventListener("click", (e) => { if (e.target.closest("a")) cekmece(false); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") { cekmece(false); kapatDn(); kapatSonuc(); } });

  // okunan bölümü içindekilerde işaretle
  const baglar = $$("#icindekiler a");
  const hedefler = baglar.map((a) => document.getElementById(decodeURIComponent(a.hash.slice(1)))).filter(Boolean);
  const izleyici = new IntersectionObserver((girdiler) => {
    for (const g of girdiler) {
      if (!g.isIntersecting) continue;
      baglar.forEach((a) => a.classList.toggle("etkin", a.hash === "#" + g.target.id));
    }
  }, { rootMargin: "-70px 0px -70% 0px" });
  hedefler.forEach((h) => izleyici.observe(h));

  // dipnotlar: dokununca kutuda aç
  const dn = $("#dn-kutu");
  const kapatDn = () => { dn.hidden = true; dn.innerHTML = ""; };
  document.addEventListener("click", (e) => {
    const a = e.target.closest("a.dnref");
    if (a) {
      const not = document.getElementById(a.hash.slice(1));
      if (!not) return;
      e.preventDefault();
      dn.innerHTML = not.innerHTML;
      dn.querySelectorAll(".dn-geri").forEach((g) => g.removeAttribute("href"));
      const k = document.createElement("button");
      k.className = "kapat"; k.setAttribute("aria-label", "Kapat"); k.textContent = "✕";
      k.addEventListener("click", kapatDn);
      dn.prepend(k);
      dn.hidden = false;
      return;
    }
    if (!dn.hidden && !e.target.closest("#dn-kutu")) kapatDn();
  });

  // arama: Türkçe büyük/küçük harf ve şapka duyarsız
  const sade = (s) => s.toLocaleLowerCase("tr").normalize("NFD").replace(/[\u0300-\u036f\u064b-\u065f\u0670]/g, "")
    .replace(/ı/g, "i").replace(/[’'`ʿʾ]/g, "");
  const bloklar = $$("#metin p, #metin li, #metin td, #metin h1, #metin h2, #metin h3").map((el) => {
    const bolum = el.closest("section.bl");
    const bas = bolum && bolum.querySelector("h1");
    return { el, metin: el.textContent, sade: sade(el.textContent), yer: bas ? bas.textContent.replace("▶ Dinle", "").trim() : "" };
  });
  const sonuc = $("#sonuclar"), ara = $("#ara");
  const kapatSonuc = () => { sonuc.hidden = true; };
  const kac = (s) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  let sayac = 0;
  ara.addEventListener("input", () => {
    const q = sade(ara.value.trim());
    if (q.length < 2) { kapatSonuc(); return; }
    const bul = [];
    for (const b of bloklar) {
      const i = b.sade.indexOf(q);
      if (i < 0) continue;
      bul.push({ b, i });
      if (bul.length >= 60) break;
    }
    sonuc.innerHTML = bul.length ? bul.map(({ b, i }, n) => {
      const bas = Math.max(0, i - 50), son = Math.min(b.metin.length, i + q.length + 70);
      const s = (bas ? "…" : "") + kac(b.metin.slice(bas, i)) + "<mark>" + kac(b.metin.slice(i, i + q.length)) + "</mark>"
        + kac(b.metin.slice(i + q.length, son)) + (son < b.metin.length ? "…" : "");
      return `<a href="#" data-n="${bloklar.indexOf(b)}"><span class="yer">${kac(b.yer)}</span>${s}</a>`;
    }).join("") : "<p>Bulunamadı.</p>";
    sonuc.hidden = false;
    sayac = bul.length;
  });
  sonuc.addEventListener("click", (e) => {
    const a = e.target.closest("a[data-n]");
    if (!a) return;
    e.preventDefault();
    const el = bloklar[+a.dataset.n].el;
    kapatSonuc();
    el.scrollIntoView({ block: "center" });
    el.classList.remove("isik"); void el.offsetWidth; el.classList.add("isik");
  });
  ara.addEventListener("keydown", (e) => { if (e.key === "Enter") { const a = $("a[data-n]", sonuc); if (a) a.click(); } });

  // ses: âyet tilâveti ve sesli anlatım (tek çalar)
  const calar = $("#calar");
  const ses = new Audio();
  let kuyruk = [], aktif = null;
  const sure = (t) => isFinite(t) ? Math.floor(t / 60) + ":" + String(Math.floor(t % 60)).padStart(2, "0") : "–";
  const isaretle = (dg) => { if (aktif) aktif.classList.remove("calar-etkin"); aktif = dg; if (dg) dg.classList.add("calar-etkin"); };
  const cal = async (src, t, dg, ad) => {
    try {
      if (!ses.src.endsWith(src)) { ses.src = src; }
      if (t != null) ses.currentTime = t;
      await ses.play();
      isaretle(dg);
      if (calar) { calar.hidden = false; $("#cal-ad").textContent = ad || ""; }
    } catch (e) { isaretle(null); }
  };
  ses.addEventListener("ended", () => {
    if (kuyruk.length) { const s = kuyruk.shift(); cal(s, 0, aktif, $("#cal-ad") ? $("#cal-ad").textContent : ""); }
    else isaretle(null);
  });
  document.addEventListener("click", (e) => {
    const tl = e.target.closest("button.tl");
    if (tl) {
      if (aktif === tl && !ses.paused) { ses.pause(); isaretle(null); return; }
      kuyruk = tl.dataset.ses.split(" ");
      cal(kuyruk.shift(), 0, tl, "Tilâvet");
      return;
    }
    const d = e.target.closest("button.dinle");
    if (d) {
      kuyruk = [];
      const bas = d.closest("h1,h2,header,.paralel-tek");
      const ad = bas ? (bas.querySelector(".p-baslik,h1,h2") || bas).textContent.replace("▶ Dinle", "").trim() : "";
      cal("ses/anlatim.mp3", parseFloat(d.dataset.t), d, ad);
    }
  });
  const hepsi = $("#hepsini-dinle");
  if (hepsi) hepsi.addEventListener("click", () => { kuyruk = []; cal("ses/anlatim.mp3", 0, hepsi, $("#ust-ad").textContent); });
  if (calar) {
    const konum = $("#cal-konum"), dur = $("#cal-dur");
    ses.addEventListener("timeupdate", () => {
      if (ses.duration) konum.value = Math.round(ses.currentTime / ses.duration * 1000);
      $("#cal-sure").textContent = sure(ses.currentTime) + " / " + sure(ses.duration);
    });
    ses.addEventListener("play", () => { dur.textContent = "❚❚"; dur.setAttribute("aria-label", "Duraklat"); });
    ses.addEventListener("pause", () => { dur.textContent = "▶"; dur.setAttribute("aria-label", "Çal"); });
    konum.addEventListener("input", () => { if (ses.duration) ses.currentTime = konum.value / 1000 * ses.duration; });
    dur.addEventListener("click", () => { if (ses.paused) ses.play().catch(() => {}); else ses.pause(); });
    $("#cal-kapat").addEventListener("click", () => { ses.pause(); calar.hidden = true; isaretle(null); });
  }
  addEventListener("claude:export", (e) => e.detail && e.detail.setRows && e.detail.setRows("#metin p",
    bloklar.filter((b) => b.el.tagName === "P").map((b) => ({ "Bölüm": b.yer, "Metin": b.metin }))));
}
