import { initializeApp } from "https://www.gstatic.com/firebasejs/10.8.0/firebase-app.js";
import { getAuth, signInAnonymously, GoogleAuthProvider, signInWithPopup, onAuthStateChanged, signOut } from "https://www.gstatic.com/firebasejs/10.8.0/firebase-auth.js";
import { getFirestore, collection, addDoc, deleteDoc, doc, query, orderBy, limit, onSnapshot, serverTimestamp }
  from "https://www.gstatic.com/firebasejs/10.8.0/firebase-firestore.js";

const app = initializeApp({
  apiKey: "AIzaSyC1dC4f5h8_WeOQnvrblH3VJ8pdeU4Iey4",
  authDomain: "riverxia-dev-portfolio.firebaseapp.com",
  projectId: "riverxia-dev-portfolio",
  appId: "1:921793007466:web:bd7d01052795a5b6b21f13",
});
const auth = getAuth(app);
const entries = collection(getFirestore(app), "guestbookEntries");
const ADMIN_HASH = "faf863681b8a634b1a95cb3058937ce4e69cee4c2b3459b137c61c4d1e49f0c9"; // sha256 of admin email
const sha256 = async s => [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)))].map(b => b.toString(16).padStart(2, "0")).join("");
const $ = (tag, props = {}, ...kids) => { const el = Object.assign(document.createElement(tag), props); kids.forEach(k => el.append(k)); return el; };
const root = document.getElementById("guestbook");
let admin = false, count = 25, unsubscribe;

function entry(e) {
  const head = $("div", { className: "chead" }, $("b", { textContent: e.name }), $("span", { className: "dim", textContent: " " + (e.timestamp?.toDate().toLocaleDateString() || "just now") }));
  if (e.website && /^https?:\/\//i.test(e.website)) head.append(" ", $("a", { href: e.website, rel: "nofollow noopener noreferrer ugc", textContent: "[site]" }));
  const box = $("div", { className: "gbe" }, head, $("p", { className: "cbody", textContent: e.message }));
  if (admin) {
    const del = $("button", { type: "button", className: "link", textContent: "[delete]" });
    del.onclick = async () => {
      if (!confirm("delete this entry?")) return;
      try {
        await deleteDoc(doc(entries, e.id));
      } catch {
        alert("delete failed.");
      }
    };
    box.append($("div", { className: "cact" }, del));
  }
  return box;
}

function load() {
  unsubscribe?.();
  const list = document.getElementById("gblist");
  const more = document.getElementById("gbmore");
  list.textContent = "loading...";
  more.hidden = true;
  unsubscribe = onSnapshot(query(entries, orderBy("timestamp", "desc"), limit(count + 1)), snapshot => {
    list.replaceChildren(...snapshot.docs.slice(0, count).map(d => entry({ ...d.data(), id: d.id })));
    if (snapshot.empty) list.textContent = "nobody yet. be the first!";
    more.hidden = snapshot.size <= count;
  }, () => { list.textContent = "could not load the guestbook."; });
}

function form() {
  const name = $("input", { type: "text", placeholder: "your name", maxLength: 49 });
  const msg = $("textarea", { placeholder: "say hi! (500 characters max)", maxLength: 499, rows: 4 });
  const site = $("input", { type: "url", placeholder: "your website (optional, https://...)", maxLength: 199 });
  const trap = $("input", { type: "text", className: "hp", tabIndex: -1, autocomplete: "off" });
  const note = $("p", { className: "dim", role: "status" });
  const btn = $("button", { type: "button", textContent: "sign it" });
  btn.onclick = async () => {
    if (!name.value.trim() || !msg.value.trim()) { note.textContent = "please fill in your name and a message."; return; }
    btn.disabled = true; btn.textContent = "signing...";
    try {
      if (trap.value) return;
      const website = site.value.trim();
      if (website && (!site.checkValidity() || !/^https?:\/\//i.test(website))) {
        note.textContent = "enter an http or https website.";
        return;
      }
      await auth.authStateReady();
      if (!auth.currentUser) await signInAnonymously(auth);
      await addDoc(entries, {
        name: name.value.trim(), message: msg.value.trim(), website,
        timestamp: serverTimestamp(),
      });
      name.value = msg.value = site.value = "";
      note.textContent = "thanks for signing!";
    } catch {
      note.textContent = "could not sign the guestbook.";
    } finally {
      btn.disabled = false;
      btn.textContent = "sign it";
    }
  };
  return $("div", { className: "cform" }, name, msg, site, trap, btn, note);
}

function mount() {
  const adm = $("button", { type: "button", className: "link", textContent: auth.currentUser?.email ? "[log out]" : "[admin]" });
  adm.onclick = () => (auth.currentUser?.email ? signOut(auth) : signInWithPopup(auth, new GoogleAuthProvider()).catch(() => alert("login failed.")));
  const more = $("button", { type: "button", id: "gbmore", hidden: true, textContent: "load more" });
  more.onclick = () => { count += 25; load(); };
  root.replaceChildren($("h2", { textContent: "sign the guestbook" }), form(), $("h2", { textContent: "entries" }),
    $("div", { id: "gblist" }), more, $("p", { className: "dim" }, adm));
}
mount();
load();
let signedIn = false;
onAuthStateChanged(auth, async user => {
  const hasEmail = !!user?.email;
  const now = hasEmail && (await sha256(user.email)) === ADMIN_HASH;
  if (auth.currentUser !== user || (now === admin && hasEmail === signedIn)) return;
  admin = now;
  signedIn = hasEmail;
  mount();
  load();
});
