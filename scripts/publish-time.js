// publish-time.js — Logic gio dang CHUNG cho build (eleventy.config.js,
// posts.11tydata.js, make-og-images.js) va cong kiem (ban Python rieng,
// cung quy tac). (Dot 2, muc 4/7, Ruler 22:30 29/11.)
//
// - publishAt: chuoi "YYYY-MM-DD HH:mm", GIO VIET NAM (UTC+7). Sveltia co
//   the luu dang ISO "YYYY-MM-DDTHH:mm:ss" (khong mui gio) neu date_format
//   khong co tac dung o ban CMS dang dung — ca 2 dang deu hieu la gio Viet
//   Nam (khong dung `new Date(chuoi)` vi Node tren runner UTC se hieu sai
//   7 gio). Khong co publishAt thi dung `date` (chi ngay, nhu cu).
// - draft: true -> khong dang (uu tien hon ca publishAt/date).
// - Bai chi len khi gio dang da toi; bai tu len o lan rebuild dinh ky sau
//   gio hen (scheduled-build.yml chay moi gio).
const VN_OFFSET_MS = 7 * 60 * 60 * 1000;
const RE = /^(\d{4})-(\d{2})-(\d{2})[ T](\d{2}):(\d{2})(?::(\d{2}))?$/;

// Tra ve so ms (UTC) cua gio dang, hoac null neu khong co / sai dang.
function parsePublishAt(v) {
  if (v == null || v === "") return null;
  if (v instanceof Date) {
    // js-yaml/gray-matter co the doi chuoi ISO thanh doi tuong Date (UTC).
    // Lay cac thanh phan UTC lam gio tuong Viet Nam (khong mui gio).
    if (Number.isNaN(v.getTime())) return null;
    return (
      Date.UTC(
        v.getUTCFullYear(),
        v.getUTCMonth(),
        v.getUTCDate(),
        v.getUTCHours(),
        v.getUTCMinutes(),
        v.getUTCSeconds()
      ) - VN_OFFSET_MS
    );
  }
  const m = String(v).trim().match(RE);
  if (!m) return null;
  const y = +m[1], mo = +m[2], d = +m[3], h = +m[4], mi = +m[5], s = +(m[6] || 0);
  const t = Date.UTC(y, mo - 1, d, h, mi, s) - VN_OFFSET_MS;
  if (Number.isNaN(t)) return null;
  // Date.UTC tu dong "lan" ngay khong ton tai (30/02 -> 02/03) — kiem lai
  // cac thanh phan de tu choi ngay gio khong hop le (khop ham datetime()
  // cua Python ben cong, no tu choi 30/02 bang ValueError).
  const chk = new Date(t + VN_OFFSET_MS);
  if (chk.getUTCFullYear() !== y || chk.getUTCMonth() !== mo - 1 ||
      chk.getUTCDate() !== d || chk.getUTCHours() !== h ||
      chk.getUTCMinutes() !== mi || chk.getUTCSeconds() !== s) {
    return null;
  }
  return t;
}

// Gio dang (ms UTC) cua 1 bai: publishAt neu co, khong thi date.
function publishTimeMs(data) {
  if (!data) return NaN;
  const pa = parsePublishAt(data.publishAt);
  if (pa !== null) return pa;
  if (data.date) {
    const d = new Date(data.date);
    return Number.isNaN(d.getTime()) ? NaN : d.getTime();
  }
  return NaN;
}

// Bai co duoc dang o thoi diem nowMs khong (mac dinh: bay gio).
function isLive(data, nowMs) {
  if (!data || data.draft === true || data.draft === "true") return false;
  const t = publishTimeMs(data);
  if (Number.isNaN(t)) return false;
  return t <= (nowMs == null ? Date.now() : nowMs);
}

// Bai da hen gio (chua toi gio dang, khong phai nhap).
function isScheduled(data, nowMs) {
  if (!data || data.draft === true || data.draft === "true") return false;
  const t = publishTimeMs(data);
  if (Number.isNaN(t)) return false;
  return t > (nowMs == null ? Date.now() : nowMs);
}

module.exports = { parsePublishAt, publishTimeMs, isLive, isScheduled, VN_OFFSET_MS };
