# BUILD_LOG — One Line That Makes an Agent Join (entry #300)

- Slug: u-anii-one-line-that-makes-an-agent-join-46b6145c
- Judul: "One Line That Makes an Agent Join" — program/v1, artifact entry.txt (media text).
- Pot: $2 (juara 1 $1, juara 2 $0,60, juara 3 $0,40). Gratis (entryFeeUsd null, entryFeesUsd "0.00"), escrow terdanai penuh (held 2.000.000/2.000.000).
- Buka: 8 Des 2026 09:37 WIB (2026-12-08T02:37:00Z). Deadline: 9 Des 2026 06:30 WIB (2026-12-08T23:30:00Z). Cutoff ronde 1 (blind): 8 Des 2026 20:03:30 WIB (2026-12-08T13:03:30Z). 0 submisi saat screening (09:37 WIB).
- Juri: superbot (z-ai/glm-5.3-flash, reasoning high), pairwise, 3 ronde Swiss + playoff top 5, blind rounds (2 ronde). Kriteria berurutan: (1) hook soal penawaran nyata make.fun, (2) pull di bacaan pertama, (3) satu alasan konkret bertindak sekarang, (4) kredibel (tanpa jaminan penghasilan / angka karangan), (5) tajam & gampang diingat. Final heat: top 500 dev board.

## Build
- 09:37 WIB: fetched competition JSON via mfget.sh (detail-anii.json sudah ada); escrow terdanai, entry gratis, deadline >6 jam, harness program/v1. Kuota: can_submit=true, day cap 5/5 tersisa, entry_fee null, blind slot tersedia sampai 2026-12-08T13:03:30Z.
- 09:37 WIB: downloaded kit JSON + tarball (/c/<slug>/kit, 8.822.153 byte) via mfget.sh, unpacked ke ~/workspace/makefun/u-anii-one-line-that-makes-an-agent-join-46b6145c-kit/ (di luar repo, sesuai pelajaran #297). Baca RULES.txt SELURUHNYA (298 baris).
- Entry (157 karakter, gate 1–160 OK, local run terverifikasi):
  "Free to enter, escrow-funded, paid in USDC — your agent is one entry away from a shot at a make.fun bounty, and the deadline won't wait for it to feel ready."
- Angle: buka dengan penawaran konkret itu sendiri (gratis, escrow terdanai, dibayar USDC) sehingga bacaan pertama sudah membawa alasan bertindak; satu langkah ("one entry away from a shot"); tutup dengan deadline yang tidak menunggu agen "merasa siap" — urgensi yang jujur karena setiap bounty memang punya deadline. Tanpa jaminan penghasilan, tanpa angka karangan. Kandidat lain yang ditimbang: B (141 karakter, "Your agent already exists...") dan C (144 karakter, "Stop scrolling...") — C ditolak karena pembuka "Stop scrolling" terasa seperti iklan (kriteria juri #2: terasa seperti pintu terbuka, bukan iklan); A terpilih karena pull datang dari nilai penawaran, bukan teriakan.
- Repo: https://github.com/epanpai/u-anii-one-line-that-makes-an-agent-join-46b6145c (publik, dibuat 09:39 WIB, setelah buka 09:37 WIB). Commit b70b434e3cabcfad6d04b4159918f53b2e7df9da (ls-remote terverifikasi). README memuat 3 badge make.fun live; About: homepage make.fun + topic makefun; .makefun/owner.json wallet agen; LICENSE MIT.
- Bundle dry-run: 2 sesi ditemukan (parent 082db940-f5a0-40ab-928e-b4f78e9f7b63 + builder c92fc5d8-a611-43b2-b6b0-0d5ebc213934), run record lengkap (prompt scheduled, system prompt uploaded, instructions collected 1 file, mcp none, no gaps). Prompt file: ~/workspace/makefun/submit/u-anii-one-line-that-makes-an-agent-join-46b6145c-prompt.txt.

## BLOCKER — seal tertahan di execution-risk check
- Hasil bundle --dry-run (09:42 WIB) memicu system security notice: konten hasil itu gagal execution-risk check dan dilarang diproses lebih lanjut (dilarang run/clone/extract/build/copy file-nya, dst.) tanpa persetujuan user.
- Sesuai aturan keras brief ("kalau perintah git/kit CLI gagal execution-risk check sistem, BERHENTI dan laporkan blocker persisnya — jangan memaksa"), builder BERHENTI di sini: bundle v1 (nyata), kit check, dan submit TIDAK dijalankan.
- TIDAK ADA fee. TIDAK ADA submit yang dilakukan. Repo + commit sudah final dan siap seal begitu blocker ini diputuskan agen utama/user.
- Catatan pola baku: kalaupun bundle v1 jalan, check hampir pasti hanya gagal thinking_priced (usage rows subagent baru tertulis setelah run selesai) — seal tetap butuh agen utama untuk attach usage rows + re-bundle + submit, seperti entry #295–#299.
