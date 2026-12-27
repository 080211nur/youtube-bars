# YouTube playbook — Barsy & Friends

## The channel (already created by the user)
- Name: **Barsy & Friends - Nursery Rhymes & Kids Songs**
- Handle: **@BarsyKidsTV** (URL youtube.com/@BarsyKidsTV)
- Audience: American / international toddlers & preschoolers (1–5). Content language: **English**.
  (The user explicitly switched away from Kyrgyz/Russian content and asked to remove Kyrgyz-specific
  items — no kalpak hat, no yurt. Keep the look generic/"American cartoon".)
- Channel description (already set):
```
Hi friends! I'm Barsy — a little snow leopard who loves to learn and play! 🐆

Join me and my friends for bright, happy and gentle cartoons for toddlers and preschoolers!

On our channel kids will:
🎈 Learn colors, numbers and the ABCs
🎵 Sing fun nursery rhymes
🐸 Meet animals and learn their sounds
🪥 Build healthy habits — brushing teeth, washing hands and more

Made for kids ages 1–5. Calm, colorful and educational — no scary scenes, just fun learning!

New videos every week. Subscribe and let's learn together! ❤️
```

## Every time you deliver a video, also give (in code blocks, ready to paste)
1. **Title** (≤100 chars). Long videos: `Song Name 🔔 Hook | Category for Kids | Barsy & Friends`.
   Shorts: short + curiosity + `#shorts`, e.g. `Wait for the frog... ❄️🐸😂 #shorts`.
   Put the searchable song name first ("Wheels on the Bus", "Jingle Bells", "Twinkle Twinkle Little Star").
   The user did NOT want "Johny Johny" in the Yes-Papa title — use "Barsy Barsy Yes Papa".
2. **Description**: 2-line hook with emoji, what happens, lyrics if it is a song, age line
   ("Perfect for toddlers and preschoolers ages 1–5."), subscribe line, 5 hashtags.
3. **Tags**: comma-separated, ~10–12.
4. Reminders: **Audience → "Да, это видео для детей" (Made for Kids)** — mandatory (US COPPA);
   set the thumbnail file; for Shorts link the full video via "Связанное видео" (Related video).
5. Append the same texts to `youtube_texts.txt` in the output folder.

## Facts to tell the user when relevant (be accurate)
- Monetization (YPP): 1,000 subscribers + 4,000 public watch hours in 12 months, or 1,000 subs + 10M Shorts views in 90 days.
- Made-for-Kids videos: no personalized ads (lower RPM), comments off, but kids rewatch a lot.
- Reused/"inauthentic" mass-produced content is demonetized — keep every video original (own characters, own arrangement, story twist).
- Custom thumbnails may require phone verification of the channel.
- Seasonal timing matters: winter/holiday songs in December, etc.

## Copyright rules (important — the user has asked to copy existing shows)
- Never recreate other studios' characters or look (NuNu TV, Cocomelon, Kung Fu Panda, Disney…). When the
  user sends such a reference, explain briefly and make the same *idea/format* with Barsy & friends.
- Real celebrities: no. The user themself / people who consent: OK.
- Songs: only public-domain traditional songs, arranged from scratch in code. Used so far:
  Johny Johny Yes Papa (as "Barsy Barsy Yes Papa"), Twinkle Twinkle Little Star (+ verse 2 "When the blazing sun is gone"),
  Wheels on the Bus, If You're Happy and You Know It, Jingle Bells.
  Other safe PD ideas: Old MacDonald, Row Row Row Your Boat, Itsy Bitsy Spider, Baa Baa Black Sheep,
  Head Shoulders Knees and Toes, Five Little Ducks, London Bridge, Mary Had a Little Lamb, ABC song, Hickory Dickory Dock.

## ElevenLabs (connector) status — check with account_get_usage before promising voices
- Free tier, 10,000 credits/month; this month is spent (3 left). Resets ≈ 27 Dec 2026 (check `next_character_count_reset_unix`).
- TTS with `eleven_flash_v2_5` ≈ 1 credit per character. One song's spoken lines ≈ 120–150 credits.
- Voices used: kid **Teddy Twinkle – Cute Cartoon Boy** `XjGYkUkzth8BPs29fmcV`; dad **Henry – Charming Pro** `E95b3lkMWHDsKeHJaIcY`.
  Generate ALL lines of one speaker in a single call separated by " ... ", then split with ffmpeg silencedetect — cheaper than one call per line.
- Image generation (~190–210 credits each) and **video generation (needs a paid plan)** — 3D AI video like Higgsfield is not possible on free tier.
- Paid Starter plan ≈ $5/month (30k credits) — mention as the option for real sung lyrics / 3D video; never pay or upgrade yourself.
- The network blocks huggingface.co (the user declined opening it), so open-source TTS (Kokoro/Piper) is not available.
  Synthesized voice (`kid_voice`, `la`) works but sounds robotic — the user noticed. Be upfront; best fix is the user recording their own voice on the phone.
