# Nexabot Auto Content — template library

Extracted from https://nexabot.id/auto-content (page bundle, 2026-12-01). 93 templates in 9 categories. Full field/option data: `templates.json`.

How the page uses them: it posts to `/api/v1/generate` with `prompt:""`, `mode` `i2v` (photos uploaded) or `t2v`, and `extra.auto_content = {template, fields, images, lang, ratio, resolution, duration}`. The actual video prompt is written server-side by Nexabot; only the template metadata is public.

Legend: ⭐ popular · 🎙 voice-over/speech · ratio = default aspect · s = default seconds · **bold** field = required.

## UGC Ads (`ugc`, 14)

Real-looking creators promoting your product — vlogs, reviews, unboxings, try-ons.

### Vlog Product Review
`ugc-vlog-review` · 9:16 · 15s · tags: review, vlog, selfie

A creator holds your product and chats to the phone camera like a real vlog.

- Photos: Product photo; Face / person photo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Key benefits / what to highlight — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default bedroom]; Call to action — e.g. Check out now, link in bio!

### Unboxing
`ugc-unboxing` · 9:16 · 15s · tags: unboxing, reveal, pov

Hands open the package on a table, reveal the product and react to it.

- Photos: Product photo; Face / person photo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; What is inside / what to show off — e.g. Pink box, gold seal, 3 mini serums and a card; Presenter [Woman / Man; default female]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default living-room]; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default friendly]; Call to action — e.g. Check out now, link in bio!

### Fitting Room Try-On
`ugc-fitting-room` · 9:16 · 15s · tags: fashion, try-on, mirror

Mirror selfie in a store fitting room — trying the outfit on, turning around, showing details.

- Photos: Outfit / item photo; Face / person photo
- Fields: **Brand / store name** — e.g. Glowra; Item name — e.g. Linen oversized shirt, sage green; Fit & details to show — e.g. Flowy fit, hidden pockets, soft fabric, comes in 4 colors; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default excited]; Call to action — e.g. Check out now, link in bio!

### Get Ready With Me
`ugc-grwm` · 9:16 · 15s · tags: grwm, routine, beauty

GRWM routine at the mirror where your product is the hero step, chatting casually.

- Photos: Product photo; Face / person photo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; How it is used / benefits — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Presenter [Woman / Man; default female]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Time & lighting [Soft daylight / Golden hour / Night / warm lamps / Clean studio light; default day]; Custom line to say (optional) — Leave empty and we will write a natural line for you; Call to action — e.g. Check out now, link in bio!

### Before & After
`ugc-before-after` · 9:16 · 10s · tags: transformation, result, proof

Shows the problem first, then the result after using your product — a quick transformation.

- Photos: Product photo; Face / person photo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Before (the problem) — e.g. Dull, oily skin with big pores; After (the result) — e.g. Fresh, glowing, smooth skin; Presenter [Woman / Man; default female]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default bathroom]; Call to action — e.g. Check out now, link in bio!

### Honest Testimonial
`ugc-honest-review` · 9:16 · 15s · tags: testimonial, talking head, trust

Close-up talking head giving a calm, honest review — feels like a real customer.

- Photos: Product photo; Face / person photo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Their experience / result — e.g. Used it for 2 weeks, my back pain is way better, sleeping well again; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default living-room]; Custom line to say (optional) — Leave empty and we will write a natural line for you

### Day in My Life
`ugc-day-in-life` · 9:16 · 15s · tags: vlog, lifestyle, placement

Quick daily-life vlog moments with your product naturally used along the way.

- Photos: Product photo; Face / person photo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; When / how they use it in the day — e.g. Morning coffee at the desk, refill at the gym, before bed; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Lifestyle — e.g. College student, remote worker, new mom

### Car Selfie Review
`ugc-car-review` · 9:16 · 15s · tags: car, selfie, review

Sitting in a parked car, phone on the dashboard, giving a quick honest take.

- Photos: Product photo; Face / person photo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Key benefits / what to highlight — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Lighting [Soft daylight / Golden hour / Night / warm lamps / Clean studio light; default day]; Call to action — e.g. Check out now, link in bio!

### Street Interview
`ugc-street-interview` · 9:16 · 15s · tags: interview, street, mic

A host with a mic stops someone on the street who then praises your product.

- Photos: Product photo; Face / person photo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Interview question — e.g. What is the one skincare product you can not live without?; Key benefits / what to highlight — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Person interviewed [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Street / city — e.g. Busy street in Jakarta

### Problem → Solution Hook
`ugc-problem-solution` · 9:16 · 10s · tags: hook, problem, solution

Opens with a relatable frustration, then your product saves the day.

- Photos: Product photo; Face / person photo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; The problem — e.g. Phone always dies before lunch; How the product solves it — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Presenter [Woman / Man; default female]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default bedroom]; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default funny]

### ASMR Product Demo 🎙
`ugc-asmr-demo` · 9:16 · 8s · tags: asmr, satisfying, close-up

Close-up hands, satisfying textures and crisp sounds — no talking.

- Photos: Product photo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Satisfying actions / sounds — e.g. Peel the seal, click the cap, pump the thick gel, tap the glass jar; Surface [White marble / Warm wood / Soft linen / Bathroom vanity; default marble]; Lighting [Soft daylight / Golden hour / Night / warm lamps / Clean studio light; default day]

### Haul / Favorites
`ugc-haul` · 9:16 · 15s · tags: haul, favorites, shopping

A creator shows off a bag of new finds — your product is the favorite.

- Photos: Product photo; Face / person photo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Why it is the favorite — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Presenter [Woman / Man; default female]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default bedroom]; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default excited]; Call to action — e.g. Check out now, link in bio!

### First Impression Reaction
`ugc-first-impression` · 9:16 · 10s · tags: reaction, first try, taste test

Trying the product for the very first time with a genuine, surprised reaction.

- Photos: Product photo; Face / person photo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; What surprises them — e.g. Way creamier than expected, not too sweet, smells like vanilla; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default bedroom]

### Couple / Friends Recommend
`ugc-duo-recommend` · 9:16 · 15s · tags: duo, friends, couple

Two people side by side hyping your product together in a fun, natural chat.

- Photos: Product photo; Face photo (one person)
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Key benefits / what to highlight — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Who [Couple / Two female friends / Two male friends / Friends (man & woman) / Mother & daughter; default couple]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default living-room]; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default funny]; Call to action — e.g. Check out now, link in bio!

## Product Showcase (`product`, 11)

Polished commercials and hero shots that make the product the star.

### 360° Studio Turntable 🎙
`product-studio-turntable` · 16:9 · 8s · tags: 360, studio, hero shot

Your product slowly spins on a turntable in a clean studio — a perfect hero shot.

- Photos: Product photo; Logo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Details to show off (optional) — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Background color / surface — e.g. soft peach seamless backdrop; Visual style [Cinematic / Bright & clean / Moody & dramatic / Minimal; default bright]

### Cinematic Luxury Reveal 🎙
`product-luxury-reveal` · 16:9 · 10s · tags: luxury, cinematic, reveal

A dark, elegant reveal with light sweeping across your product — premium ad feel.

- Photos: Product photo; Logo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Key benefits / what to highlight — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Reveal surface [Black marble / Flowing silk / Dark velvet / Wet stone & water / Warm gold reflections; default marble]

### Lifestyle In-Use Commercial
`product-lifestyle-commercial` · 16:9 · 15s · tags: lifestyle, commercial, voice-over

A real person enjoying your product in everyday life, with a warm voice-over.

- Photos: Product photo; Face / person photo; Logo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Key benefits / what to highlight — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default bedroom]; Lighting [Soft daylight / Golden hour / Night / warm lamps / Clean studio light; default day]; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]

### Tech Gadget Reveal 🎙
`product-tech-reveal` · 16:9 · 10s · tags: tech, gadget, reveal

Sleek dark-studio reveal with rim light, macro details and a final hero pose.

- Photos: Product photo; Logo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Features to highlight — e.g. Aluminium body, 40h battery, RGB glow; Visual style [Cinematic / Bright & clean / Moody & dramatic / Minimal; default moody]

### Liquid Splash Macro 🎙
`product-liquid-splash` · 9:16 · 8s · tags: splash, slow motion, beverage, cosmetics

Slow-motion splashes and droplets around your bottle — great for drinks and cosmetics.

- Photos: Product photo; Logo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Liquid / splash type — e.g. fresh orange juice, clear serum, milk; Background color / surface — e.g. soft peach seamless backdrop; Key benefits / what to highlight — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day

### Unboxing to Hero Shot 🎙
`product-unbox-hero` · 9:16 · 10s · tags: unboxing, packaging, hero shot

The box opens by itself and the product rises into a glowing hero shot — no hands.

- Photos: Product photo; Logo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; What is inside / details (optional) — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Visual style [Cinematic / Bright & clean / Moody & dramatic / Minimal; default cinematic]

### Floating Levitation 🎙
`product-levitation` · 9:16 · 8s · tags: floating, levitation, ingredients

Your product floats in mid-air, surrounded by its ingredients drifting around it.

- Photos: Product photo; Logo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Floating elements — e.g. coffee beans, cinnamon sticks, caramel drops; Background color / surface — e.g. soft peach seamless backdrop

### Product in Nature 🎙
`product-nature` · 16:9 · 10s · tags: nature, outdoor, cinematic

Your product placed in a breathtaking natural scene with drifting camera moves.

- Photos: Product photo; Logo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Nature scene [Mossy forest / Tropical beach / Mountain stream / Flower field / Desert dunes / Snowy peak; default forest]; Lighting [Soft daylight / Golden hour / Night / warm lamps / Clean studio light; default golden]; Mood / details (optional) — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day

### Before / After Demo
`product-before-after` · 9:16 · 15s · tags: before after, demo, presenter

A presenter shows the problem, uses your product, then reveals the result.

- Photos: Product photo; Face / person photo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Before (the problem) — e.g. dull, stained white sneakers; After (the result) — e.g. bright, spotless sneakers like new; Presenter [Woman / Man; default female]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Custom line to say (optional) — Leave empty and we will write a natural line for you; Call to action — e.g. Check out now, link in bio!

### Flat-Lay Stop-Motion 🎙
`product-stop-motion` · 9:16 · 8s · tags: stop motion, flat lay, playful

Playful top-down stop-motion: props pop in and arrange around your product.

- Photos: Product photo; Logo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Props around the product — e.g. lemon slices, mint leaves, ice cubes; Background color / surface — e.g. soft peach seamless backdrop

### Narrated TV Commercial
`product-voiceover-commercial` · 16:9 · 15s · tags: commercial, voice-over, tv ad

A polished multi-shot commercial with a professional voice-over and call to action.

- Photos: Product photo; Logo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Key benefits / what to highlight — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Target audience — e.g. Busy moms, college students; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default luxury]; Visual style [Cinematic / Bright & clean / Moody & dramatic / Minimal; default cinematic]; Custom line to say (optional) — Leave empty and we will write a natural line for you; Call to action — e.g. Check out now, link in bio!

## Fashion & Beauty (`fashion`, 10)

Lookbooks, makeup, skincare and outfit content.

### Catwalk Show 🎙
`fashion-catwalk-show` · 9:16 · 10s · tags: catwalk, fashion show, outfit

A model walks your outfit down a fashion-show catwalk with flashing cameras.

- Photos: Outfit / item photo; Model face (optional)
- Fields: **Brand / label (optional)** — e.g. Glowra; Fabric / collection notes — e.g. Flowy satin, emerald green, Raya 2026 collection; Show venue [Classic fashion-week hall / Minimal white studio / Outdoor garden / City rooftop at night; default hall]; Model [Woman / Man; default female]; Model look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Visual style [Cinematic / Bright & clean / Moody & dramatic / Minimal; default cinematic]

### Street Style Lookbook 🎙
`fashion-street-lookbook` · 9:16 · 10s · tags: lookbook, street style, OOTD

Confident street-style walk through the city wearing your outfit — lookbook vibes.

- Photos: Outfit / item photo; Model face (optional)
- Fields: **Brand / label (optional)** — e.g. Glowra; Street / city — e.g. Old Town Jakarta, Seoul Seongsu-dong; Model [Woman / Man; default female]; Model age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Model look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Lighting [Soft daylight / Golden hour / Night / warm lamps / Clean studio light; default golden]

### Outfit Change Transition 🎙
`fashion-outfit-transition` · 9:16 · 8s · tags: transition, glow up, OOTD

Casual clothes to your outfit in one snappy transition on the beat drop.

- Photos: The new outfit; Model face (optional)
- Fields: **Brand / label (optional)** — e.g. Glowra; Starting outfit [Pajamas / Oversized hoodie / Plain T-shirt & shorts / Gym wear; default pajamas]; Transition move [Spin around / Jump / Finger snap / Hand covers the lens; default spin]; Setting [Bedroom mirror / City street / Plain studio wall; default bedroom]; Model [Woman / Man; default female]; Model look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]

### Modest & Hijab Fashion
`fashion-modest-showcase` · 9:16 · 10s · tags: hijab, modest, muslimah

An elegant hijabi model presents your modest outfit and talks about it.

- Photos: Outfit / item photo; Model face (optional); Logo
- Fields: Brand name — e.g. Glowra; **Outfit / collection name** — e.g. Aira Abaya Series; What to highlight — e.g. Breathable voal, wudhu-friendly sleeves, 6 colors; Model age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default luxury]; Custom line to say (optional) — Leave empty and we will write a natural line for you; Call to action — e.g. Check out now, link in bio!

### Skincare Routine ASMR 🎙
`fashion-skincare-asmr` · 9:16 · 10s · tags: skincare, ASMR, routine

Calming close-up skincare routine with satisfying textures and ASMR sounds.

- Photos: Product photo; Model face (optional)
- Fields: Brand name — e.g. Glowra; Product name — e.g. Hydra Glow Serum 30ml; Texture / feel — e.g. Lightweight gel, absorbs fast, dewy finish; Presenter [Woman / Man; default female]; Model age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Model look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Lighting [Soft daylight / Golden hour / Night / warm lamps / Clean studio light; default day]

### Lipstick & Makeup Swatch 🎙
`fashion-makeup-swatch` · 9:16 · 8s · tags: lipstick, swatch, makeup

Macro close-up swatches showing the true color and texture of your makeup.

- Photos: Product photo; Model face (optional)
- Fields: Brand name — e.g. Glowra; Product name — e.g. Velvet Matte Lip Cream; Shade / finish — e.g. 05 Rosewood, satin matte; Swatch type [Applied on lips / Swatch on the arm / Arm swatch then lips; default lips]; Skin tone / look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Visual style [Cinematic / Bright & clean / Moody & dramatic / Minimal; default bright]

### Perfume Cinematic 🎙
`fashion-perfume-cinematic` · 9:16 · 10s · tags: perfume, fragrance, luxury

A dreamy, high-end fragrance commercial built around your perfume bottle.

- Photos: Perfume bottle photo; Model face (optional)
- Fields: Brand name — e.g. Glowra; Perfume name — e.g. Noir Jasmine EDP 50ml; Scent notes — e.g. Jasmine, vanilla, sandalwood; Mood [Blooming flower garden / Fresh ocean breeze / Dark, sensual night / Sunny citrus summer / Warm oud & desert; default floral]; Visual style [Cinematic / Bright & clean / Moody & dramatic / Minimal; default cinematic]

### Jewelry & Watch Macro 🎙
`fashion-jewelry-macro` · 9:16 · 8s · tags: jewelry, watch, macro

Glittering macro shots of your jewelry or watch with slow, luxurious light play.

- Photos: Jewelry / watch photo; Model (optional, to wear it)
- Fields: Brand name — e.g. Glowra; Item name — e.g. Aurora 18K Gold Ring; Material / details — e.g. 18K rose gold, lab diamond, sapphire crystal; Presentation [Black velvet / White marble / Flowing silk / Worn by a model; default velvet]; Visual style [Cinematic / Bright & clean / Moody & dramatic / Minimal; default moody]

### Glossy Hair Flip
`fashion-hair-flip` · 9:16 · 8s · tags: haircare, shampoo, slow motion

Slow-motion hair flip showing shiny, healthy hair — perfect for hair-care brands.

- Photos: Hair product photo; Model face (optional)
- Fields: Brand name — e.g. Glowra; Product name — e.g. Silk Repair Hair Serum; Key benefits / what to highlight — e.g. Frizz-free 72 hours, argan oil, mirror shine; Hair type [Long & straight / Soft waves / Bouncy curls / Short bob; default straight]; Presenter look [Southeast Asian / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Voiceover line (optional) — Leave empty and we will write a natural line for you

### Photoshoot Behind the Scenes
`fashion-photoshoot-bts` · 9:16 · 10s · tags: BTS, photoshoot, editorial

BTS of a pro photoshoot: flashes, posing and a photographer hyping your outfit.

- Photos: Outfit / item photo; Model face (optional)
- Fields: **Brand / label (optional)** — e.g. Glowra; Shoot concept — e.g. Y2K denim editorial, Lebaran family catalog; Location [Photo studio / Beach / Urban rooftop / Garden; default studio]; Model [Woman / Man; default female]; Model look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Photographer's line (optional) — Leave empty and we will write a natural line for you

## Food & Drink (`food`, 9)

Mouth-watering food, drinks, cafés and restaurant promos.

### Sizzle ASMR Close-Up 🎙
`food-asmr-sizzle` · 9:16 · 8s · tags: asmr, sizzle, close-up

Macro close-ups of sizzling, steaming, crunchy food with crisp ASMR sounds.

- Photos: Food / drink photo; Logo
- Fields: Dish / drink name — e.g. Nasi Goreng Kampung; **Restaurant / café / brand name** — e.g. Kopi Senja Café; Moments to show — e.g. cheese pull, crispy bite, sauce drizzle; Visual style [Cinematic / Bright & clean / Moody & dramatic / Minimal; default moody]

### Overhead Quick Recipe 🎙
`food-recipe-overhead` · 9:16 · 15s · tags: recipe, overhead, cooking

Top-down hands-only recipe video: ingredients go in fast, ending on the finished dish.

- Photos: Food / drink photo; **Featured product (optional)**
- Fields: Dish / drink name — e.g. Nasi Goreng Kampung; Recipe steps — e.g. 1. Fry garlic 2. Add rice 3. Sauce 4. Fried egg on top; **Featured brand (optional)** — e.g. Glowra; Lighting [Soft daylight / Golden hour / Night / warm lamps / Clean studio light; default day]

### Street Food Vendor Promo
`food-street-vendor` · 9:16 · 15s · tags: street food, vendor, local

A lively vendor cooks at the stall and invites customers — authentic street vibe.

- Photos: Food / drink photo; Face / person photo; Place photo
- Fields: Stall / shop name — e.g. Kopi Senja Café; Dish / drink name — e.g. Nasi Goreng Kampung; City / location — e.g. Bali, Indonesia; Presenter [Woman / Man; default female]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Custom line to say (optional) — Leave empty and we will write a natural line for you; Call to action — e.g. Check out now, link in bio!

### Barista Latte Art 🎙
`food-barista-latte` · 9:16 · 10s · tags: coffee, barista, café

Espresso pour, milk steaming and latte art forming in a cozy café — pure café ASMR.

- Photos: Drink photo; Place photo; Logo
- Fields: **Café name** — e.g. Kopi Senja Café; Drink name — e.g. Iced Palm Sugar Latte; Key benefits / what to highlight — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Lighting [Soft daylight / Golden hour / Night / warm lamps / Clean studio light; default day]

### Restaurant Walkthrough with Host
`food-restaurant-host` · 9:16 · 15s · tags: restaurant, host, promo

A host walks in, shows the vibe and signature dish, then takes a happy bite.

- Photos: Food / drink photo; Place photo; Face / person photo
- Fields: Restaurant / café name — e.g. Kopi Senja Café; City / location — e.g. Bali, Indonesia; Signature dish — e.g. Nasi Goreng Kampung; Presenter [Woman / Man; default female]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Custom line to say (optional) — Leave empty and we will write a natural line for you; Call to action — e.g. Check out now, link in bio!

### Taste Test Reaction
`food-taste-test` · 9:16 · 10s · tags: mukbang, reaction, taste test

Mukbang-style first bite and honest, delighted reaction straight to camera.

- Photos: Food / drink photo; Face / person photo
- Fields: Dish / drink name — e.g. Nasi Goreng Kampung; **Restaurant / café / brand name** — e.g. Kopi Senja Café; Flavor / texture to mention — e.g. super crispy, spicy, sweet soy glaze; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default excited]; Custom line to say (optional) — Leave empty and we will write a natural line for you

### Drink Pour & Splash 🎙
`food-drink-pour` · 9:16 · 8s · tags: drink, pour, splash

Ice drops, a slow-motion pour and frosty condensation — irresistible drink shot.

- Photos: Drink / bottle photo; Logo
- Fields: Drink name — e.g. Mango Fizzy Tea; **Brand name** — e.g. Glowra; Ice / fruit / garnish — e.g. ice cubes, mango cubes, mint; Background color / surface — e.g. soft peach seamless backdrop

### Dessert Slow Motion 🎙
`food-dessert-slowmo` · 9:16 · 8s · tags: dessert, slow motion, sweet

Chocolate drizzle, sugar dust and soft cuts in dreamy slow motion.

- Photos: Food / drink photo; Logo
- Fields: Dish / drink name — e.g. Nasi Goreng Kampung; **Restaurant / café / brand name** — e.g. Kopi Senja Café; Moments to show — e.g. chocolate drizzle, powdered sugar, fork cutting a molten center; Visual style [Cinematic / Bright & clean / Moody & dramatic / Minimal; default cinematic]

### New Menu Launch
`food-menu-launch` · 9:16 · 10s · tags: new menu, launch, promo

Hype announcement of a new menu item with dramatic food shots and a voice-over.

- Photos: Food / drink photo; Place photo; Logo
- Fields: Restaurant / brand name — e.g. Kopi Senja Café; New menu item — e.g. Nasi Goreng Kampung; Price / promo (optional) — e.g. Only Rp25.000, buy 1 get 1 this week; Key benefits / what to highlight — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default excited]; Custom line to say (optional) — Leave empty and we will write a natural line for you; Call to action — e.g. Check out now, link in bio!

## Tutorial & How-to (`tutorial`, 9)

Step-by-step demos, recipes, DIY and quick tips.

### Product How-to Demo
`tutorial-product-howto` · 9:16 · 15s · tags: how-to, demo, product

A presenter shows step by step how to use your product, with close-up hand shots.

- Photos: Product photo; Face / person photo
- Fields: **Brand name** — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; How to use it (steps) — e.g. 1. Shake well 2. Spray on damp hair 3. Comb through; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default bathroom]

### Quick Recipe Step-by-Step
`tutorial-recipe` · 9:16 · 15s · tags: recipe, cooking, food

Fast-paced cooking tutorial: ingredients, overhead hand shots and the final plated dish.

- Photos: **Finished dish photo (optional)**; Face / person photo
- Fields: Dish name — e.g. Creamy garlic butter shrimp; Ingredients & steps — e.g. Melt butter, sauté garlic, add shrimp, pour cream, simmer 3 minutes; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default friendly]

### Makeup & Skincare Tutorial
`tutorial-beauty` · 9:16 · 15s · tags: makeup, skincare, beauty

Mirror-style beauty tutorial: apply each step on camera with a natural before–after feel.

- Photos: **Product photo (optional)**; Face / person photo
- Fields: Look / routine — e.g. 5-minute natural glowing makeup; **Product used (optional)** — e.g. Anti-Dandruff Shampoo 250ml; Steps / key points — e.g. 1. Moisturizer 2. Skin tint 3. Cream blush 4. Tinted lip balm; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Lighting [Soft daylight / Golden hour / Night / warm lamps / Clean studio light; default day]

### DIY & Craft Guide
`tutorial-diy` · 9:16 · 15s · tags: diy, craft, handmade

Hands-on craft or home DIY project from raw materials to the finished piece.

- Photos: **Finished item / materials photo**; Face / person photo
- Fields: Project — e.g. Macramé plant hanger from cotton rope; Steps / key points — e.g. 1. Cut 8 ropes 2. Tie a gathering knot 3. Make square knots 4. Hang the pot; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Lighting [Soft daylight / Golden hour / Night / warm lamps / Clean studio light; default day]

### Exercise Demo with Trainer
`tutorial-fitness` · 9:16 · 15s · tags: fitness, workout, trainer

A fit trainer demonstrates an exercise with correct form and quick coaching cues.

- Photos: Face / person photo; Gym / place photo
- Fields: Exercise — e.g. Bodyweight squat for beginners; Form cues — e.g. Feet shoulder-width, chest up, knees over toes, push through heels; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default gym]

### App & Phone Tutorial
`tutorial-app-screen` · 9:16 · 15s · tags: app, phone, tech

A presenter holds a phone and taps through an app feature, pointing at the screen.

- Photos: Face / person photo; App logo (optional)
- Fields: **App name (optional)** — e.g. Saku Wallet; What to teach — e.g. How to split a bill with friends; Steps / key points — e.g. 1. Open the app 2. Tap Split 3. Pick friends 4. Send request; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default office]

### Quick Life Hack
`tutorial-life-hack` · 9:16 · 15s · tags: life hack, tips, viral

A snappy “did you know?” trick shown in seconds with a satisfying result.

- Photos: **Item used (optional)**; Face / person photo
- Fields: The hack — e.g. Peel garlic in 10 seconds with two bowls; How it works — e.g. Put cloves in a bowl, cover with another bowl, shake hard; Custom line to say (optional) — Leave empty and we will write a natural line for you; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default kitchen]; Presenter [Woman / Man; default female]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default funny]

### Whiteboard Lesson
`tutorial-whiteboard` · 16:9 · 15s · tags: study, education, teacher

A teacher explains a concept at a whiteboard with simple diagrams and arrows.

- Photos: Face / person photo; Classroom photo (optional)
- Fields: Lesson topic — e.g. How compound interest grows your savings; Key points — e.g. Interest earns interest, time matters most, start early; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]

### Unboxing & Setup Guide
`tutorial-unbox-setup` · 9:16 · 15s · tags: unboxing, setup, gadget

Open the box, show what is inside and set the product up step by step.

- Photos: Product photo; Face / person photo
- Fields: **Brand name** — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Setup steps — e.g. 1. Charge 30 min 2. Hold power button 3. Pair with phone; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default office]

## Presenter & Talking Head (`talking`, 11)

A presenter talking to camera — explainers, news, podcasts, testimonials.

### Explainer to Camera
`talking-explainer` · 9:16 · 15s · tags: explainer, talking head, education

A presenter explains a topic straight to camera in a clear, engaging way.

- Photos: Face / person photo; Background place (optional)
- Fields: Topic — e.g. Why you should start an emergency fund; Key points — e.g. Covers 3–6 months of expenses, keep it separate, automate savings; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default friendly]; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default office]

### News Anchor Desk
`talking-news-anchor` · 16:9 · 15s · tags: news, anchor, broadcast

A professional anchor delivers your news or update from a TV-style studio desk.

- Photos: Face / person photo; Channel / brand logo (optional)
- Fields: Headline — e.g. Local café chain opens its 10th branch; News details — e.g. Opening this Saturday in Bandung, first 100 guests get free coffee; **Channel / brand name (optional)** — e.g. Nusantara Daily; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]

### Podcast Studio Clip
`talking-podcast` · 16:9 · 15s · tags: podcast, studio, clip

A podcast host speaks into a studio microphone — the perfect clip-style moment.

- Photos: Face / person photo; Show logo (optional)
- Fields: Topic — e.g. The one habit that changed my productivity; **Show name (optional)** — e.g. Ngobrol Santai; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default calm]

### Founder Brand Story
`talking-founder-story` · 9:16 · 15s · tags: founder, brand story, about us

The founder shares why the brand started — authentic, warm and personal.

- Photos: Face / person photo; Logo; **Product photo (optional)**
- Fields: Brand name — e.g. Glowra; Brand story — e.g. Started baking in my mom’s kitchen in 2019, now we ship across Indonesia; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default office]

### Customer Testimonial
`talking-testimonial` · 9:16 · 15s · tags: testimonial, review, social proof

A happy customer shares their honest experience with your product or service.

- Photos: Face / person photo; **Product photo (optional)**
- Fields: **Brand name** — e.g. Glowra; Product / service — e.g. Anti-Dandruff Shampoo 250ml; Their experience — e.g. Delivery was fast, skin feels softer after a week, great value; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default living-room]

### Motivational Speech
`talking-motivation` · 9:16 · 15s · tags: motivation, inspiration, speech

A powerful, cinematic motivational message delivered with conviction.

- Photos: Face / person photo; Background place (optional)
- Fields: Message theme — e.g. Discipline beats motivation; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Lighting [Soft daylight / Golden hour / Night / warm lamps / Clean studio light; default golden]; Visual style [Cinematic / Bright & clean / Moody & dramatic / Minimal; default cinematic]

### Teacher Lecture
`talking-lecture` · 16:9 · 15s · tags: lecture, teacher, education

A teacher or lecturer explains a lesson in front of a class or lecture hall.

- Photos: Face / person photo; Classroom photo (optional)
- Fields: Lesson topic — e.g. Why the sky is blue; Key points — e.g. Sunlight has all colors, blue scatters more, we see scattered light; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]

### FAQ / Customer Service Answer
`talking-faq` · 9:16 · 15s · tags: faq, customer service, support

A friendly support rep answers a common customer question clearly and kindly.

- Photos: Face / person photo; Logo
- Fields: Brand name — e.g. Glowra; Customer question — e.g. How long does shipping take?; The answer — e.g. 1–3 days in Java, 3–5 days outside Java, tracking sent by WhatsApp; Call to action — e.g. Check out now, link in bio!; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]

### Inspirational Reflection
`talking-reflection` · 9:16 · 15s · tags: reflection, inspiration, faith

A calm, respectful short reflection on faith, gratitude or life — gentle and sincere.

- Photos: Face / person photo; Background place (optional)
- Fields: Reflection theme — e.g. Gratitude in small things; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Lighting [Soft daylight / Golden hour / Night / warm lamps / Clean studio light; default golden]

### Spokesperson Announcement
`talking-announcement` · 9:16 · 15s · tags: announcement, promo, spokesperson

A confident spokesperson announces your launch, promo or event.

- Photos: Face / person photo; Logo; **Product photo (optional)**
- Fields: Brand name — e.g. Glowra; Announcement — e.g. Grand opening sale — 50% off everything; Details — e.g. This weekend only, all branches, free gift for first 50 buyers; Call to action — e.g. Check out now, link in bio!; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default excited]

### Doctor / Expert Advice
`talking-expert-advice` · 9:16 · 15s · tags: expert, doctor, advice

A professional shares general tips from their office or clinic — calm and credible.

- Photos: Face / person photo; Clinic / office photo (optional)
- Fields: Expert type [Doctor / Dentist / Nutritionist / Pharmacist / Lawyer / Financial advisor; default doctor]; Topic — e.g. 3 simple habits for better sleep; Tips to share — e.g. Same bedtime daily, no screens 1 hour before, keep the room cool; Custom line to say (optional) — Leave empty and we will write a natural line for you; Presenter [Woman / Man; default female]; Presenter age [20s / 30s–40s / 50+ / Late teens; default adult]; Presenter look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]

## Animation (`animation`, 12)

3D, 2D, anime, clay and motion-graphic animated videos.

### 3D Animated Movie Scene
`animation-3d-feature-scene` · 16:9 · 10s · tags: 3D, cartoon, cinematic

A charming scene in polished 3D animated-feature style with expressive characters.

- Photos: Character reference
- Fields: Story / scene idea — e.g. A shy little robot finds a lost kitten in the rain and gives it his umbrella; Main character — e.g. a small round robot with a dented blue shell and big glowing eyes; World / location — e.g. a floating island village at sunset; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default friendly]; Custom line to say (optional) — Leave empty and we will write a natural line for you

### Brand Mascot Ad
`animation-brand-mascot` · 9:16 · 10s · tags: mascot, ad, 3D

Your brand mascot comes alive in 3D to show off the product and deliver the call to action.

- Photos: Mascot design; **Product photo**; Logo
- Fields: Brand name — e.g. Glowra; **Product name** — e.g. Anti-Dandruff Shampoo 250ml; Mascot — e.g. a chubby yellow bee wearing a tiny chef hat; Key benefits / what to highlight — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Call to action — e.g. Check out now, link in bio!; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default excited]

### Kids Storybook with a Moral
`animation-kids-storybook` · 16:9 · 15s · tags: kids, storybook, moral

A soft watercolor picture-book story with a gentle narrator and a lesson for kids.

- Photos: Character reference
- Fields: Story / scene idea — e.g. A greedy squirrel hides all the acorns, then learns sharing keeps everyone warm in winter; Main character — e.g. a little red squirrel named Kiko; Lesson / moral — e.g. Sharing makes everyone happier; Custom line to say (optional) — Leave empty and we will write a natural line for you

### 3D Product Explainer
`animation-product-explainer` · 9:16 · 15s · tags: explainer, motion graphics, product

Motion-graphic infographic that explains how your product works, with voice-over.

- Photos: **Product photo**; Logo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; How it works / key benefits — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Target audience — e.g. Busy moms, college students; Call to action — e.g. Check out now, link in bio!

### Anime Opening Scene 🎙
`animation-anime-opening` · 16:9 · 10s · tags: anime, epic, music

An epic hand-drawn anime-style opening sequence with dynamic camera moves and music.

- Photos: Character reference
- Fields: Story / scene idea — e.g. A girl with a glowing sword runs across rooftops as the sky cracks open; Main character — e.g. a teen swordswoman with silver hair and a red scarf; World / location — e.g. a floating island village at sunset; Mood [Epic action / Emotional & nostalgic / Bright slice-of-life / Dark fantasy; default epic]

### Clay Stop-Motion Product 🎙
`animation-clay-product` · 9:16 · 10s · tags: claymation, stop-motion, product

A handmade claymation world built around your product — playful, tactile and charming.

- Photos: **Product photo**; Logo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; **Scene idea (optional)** — e.g. Tiny clay chefs build a mountain of cookies around the jar; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default funny]

### 2D Flat Explainer
`animation-flat-explainer` · 16:9 · 15s · tags: 2D, explainer, education

Rich flat-vector explainer with glowing colors, a tiny guide character and a calm narrator.

- Photos: Character reference; Logo
- Fields: Topic — e.g. Why you should drink water before coffee; Steps / key points — e.g. 1. Grind beans 2. Rinse filter 3. Pour slowly in circles; Main character — e.g. a curious office worker with round glasses; Color palette [Deep navy & cyan / Cosmic purple / Daylight mint / Ocean teal; default navy]; Call to action — e.g. Check out now, link in bio!

### Science & Nature Explainer
`animation-science-explainer` · 16:9 · 15s · tags: science, education, vector

Flat-vector science story that zooms from human scale to atoms or galaxies, with a curious narrator.

- Fields: Question or topic — e.g. Why you can't dig through the Earth; Key facts to show — e.g. The deepest hole is 12 km; rock flows like plastic; the core is as hot as the Sun’s surface; Color palette [Deep navy & cyan / Cosmic purple / Daylight mint / Ocean teal; default navy]; Custom line to say (optional) — Leave empty and we will write a natural line for you

### Vector Brand Explainer
`animation-vector-brand-explainer` · 16:9 · 15s · tags: explainer, vector, brand

Your product or service explained in a rich flat-vector style with tiny characters and a narrator.

- Photos: **Product photo**; Logo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; How it works / key benefits — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Target audience — e.g. Busy moms, college students; Color palette [Deep navy & cyan / Cosmic purple / Daylight mint / Ocean teal; default navy]; Call to action — e.g. Check out now, link in bio!

### Paper Cut-Out Story
`animation-paper-cutout` · 9:16 · 10s · tags: paper craft, handmade, story

Layered paper-craft animation with handmade textures and a warm narrated story.

- Photos: Character reference
- Fields: Story / scene idea — e.g. A paper boat sails from a rainy village to the sea and finds a lighthouse friend; Main character — e.g. a little paper boat with a sail made of a love letter; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default emotional]

### Pixel Art Game Scene 🎙
`animation-pixel-art` · 16:9 · 8s · tags: pixel art, retro, game

Retro pixel-art video-game scene with chiptune music and a side-scrolling hero.

- Photos: Character reference
- Fields: Story / scene idea — e.g. A tiny knight jumps across floating platforms to grab a golden coffee cup; Main character — e.g. a tiny knight with an oversized helmet; World / location — e.g. a neon cyber city at night

### Talking Product Character
`animation-talking-product` · 9:16 · 10s · tags: talking object, product, funny

Your product comes alive with a cute face and talks directly to viewers.

- Photos: **Product photo**; Logo
- Fields: Brand name — e.g. Glowra; Product name — e.g. Anti-Dandruff Shampoo 250ml; Key benefits / what to highlight — e.g. Removes dandruff in 3 washes, cool menthol feel, smells fresh all day; Custom line to say (optional) — Leave empty and we will write a natural line for you; Call to action — e.g. Check out now, link in bio!; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default funny]

## Skits & Storytelling (`story`, 9)

POV, comedy skits, short dramas and trending story formats.

### POV Moment
`story-pov` · 9:16 · 10s · tags: POV, relatable, trend

A relatable first-person "POV:" moment that viewers instantly recognize.

- Photos: Face / person photo
- Fields: POV situation — e.g. POV: your mom finds out you ate the cake she saved for guests; Main actor [Woman / Man; default female]; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default living-room]; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default funny]; Custom line to say (optional) — Leave empty and we will write a natural line for you

### Comedy Skit
`story-comedy-skit` · 9:16 · 15s · tags: comedy, skit, funny

A two-person comedy skit with a setup, a funny escalation and a punchline.

- Photos: Face / person photo
- Fields: Story / scene idea — e.g. A customer keeps ordering coffee with more and more absurd requests; Main actor [Woman / Man; default female]; Second character — e.g. a tired barista who stays way too polite; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default cafe]; Custom line to say (optional) — Leave empty and we will write a natural line for you

### Short Drama Cliffhanger
`story-drama-cliffhanger` · 9:16 · 15s · tags: drama, cliffhanger, series

A mini-drama episode with high emotion that ends on a shocking cliffhanger.

- Photos: Face / person photo
- Fields: Story / scene idea — e.g. A bride walks down the aisle and sees her missing sister among the guests; Main actor [Woman / Man; default female]; Other character — e.g. her cold, wealthy mother-in-law; Location — e.g. a luxury wedding hall; Visual style [Cinematic / Bright & clean / Moody & dramatic / Minimal; default moody]; Custom line to say (optional) — Leave empty and we will write a natural line for you

### Plot Twist
`story-plot-twist` · 9:16 · 10s · tags: twist, surprise, story

Builds a normal-looking situation, then flips it with an unexpected twist ending.

- Photos: Face / person photo
- Fields: Story / scene idea — e.g. A man nervously practices a marriage proposal in front of the mirror; The twist — e.g. the ring is for his dog; Main actor [Woman / Man; default female]; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default living-room]; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default funny]

### Expectation vs Reality
`story-expectation-reality` · 9:16 · 10s · tags: comparison, funny, relatable

Split comparison: the dreamy expectation versus the funny, messy reality.

- Photos: Face / person photo
- Fields: What is it about? — e.g. Working from home; Expectation — e.g. productive at a sunny desk with coffee; Reality — e.g. in pajamas on the bed, laptop on the floor; Main actor [Woman / Man; default female]

### Relatable Office / School Skit
`story-office-school` · 9:16 · 10s · tags: office, school, relatable

Everyday office or campus moments everyone has lived through, played for laughs.

- Photos: Face / person photo
- Fields: Story / scene idea — e.g. The boss says "quick question" at 4:59 pm on a Friday; Where [Office / Classroom / Campus / college / Online meeting at home; default office]; Main actor [Woman / Man; default female]; Actor age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Custom line to say (optional) — Leave empty and we will write a natural line for you

### Horror Teaser
`story-horror-teaser` · 9:16 · 10s · tags: horror, suspense, mystery

A creepy, suspenseful short with slow tension and a jump-scare ending.

- Photos: Face / person photo
- Fields: Story / scene idea — e.g. A night guard hears a child humming from an empty hospital ward; Location — e.g. an abandoned hospital corridor; Main actor [Woman / Man; default female]; Custom line to say (optional) — Leave empty and we will write a natural line for you

### Wholesome Moment
`story-wholesome` · 9:16 · 10s · tags: wholesome, emotional, kindness

A heartwarming little story — kindness, family or friendship — that makes people smile.

- Photos: Face / person photo
- Fields: Story / scene idea — e.g. A delivery driver finds a thank-you note and snacks left by a kid at the door; Main actor [Woman / Man; default female]; Other character (optional) — e.g. a 7-year-old boy waving from the window; Setting [Cozy bedroom / Bright bathroom / Home kitchen / Living room / Inside a car / Café / Office / desk / Outdoor street / Park / Gym; default outdoor]; Custom line to say (optional) — Leave empty and we will write a natural line for you

### Transformation Glow-Up 🎙
`story-transformation` · 9:16 · 8s · tags: glow up, transition, trend

The viral before → after transition on the beat drop, optionally with your product.

- Photos: Face / person photo; **Product photo**
- Fields: Before — e.g. messy hair, oversized hoodie, sleepy face; After — e.g. elegant evening dress, glam makeup, confident smile; Main actor [Woman / Man; default female]; **Brand name** — e.g. Glowra; **Product name** — e.g. Anti-Dandruff Shampoo 250ml

## Places & Business (`place`, 8)

Property tours, hotels, travel, shops and local business promos.

### Property Tour with Agent
`place-property-tour` · 16:9 · 15s · tags: real estate, house tour, listing

A friendly agent walks viewers through your house or apartment, room by room.

- Photos: Property photo; Agent face (optional); Logo
- Fields: Property — e.g. 3BR modern house, Green Hills Residence; City / location — e.g. Bali, Indonesia; Highlights — e.g. Open-plan living, private pool, 5 min to toll road; Agent [Woman / Man; default female]; Agent look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Custom line to say (optional) — Leave empty and we will write a natural line for you; Call to action — e.g. Check out now, link in bio!

### Hotel & Villa Room Tour
`place-hotel-room-tour` · 16:9 · 15s · tags: hotel, villa, staycation

A guest happily tours your hotel room or villa — bed, view, bathroom, pool.

- Photos: Room / villa photo; Guest face (optional)
- Fields: Hotel / villa name — e.g. Villa Lembah Ubud; City / location — e.g. Bali, Indonesia; Highlights — e.g. Private infinity pool, jungle view, floating breakfast; Guest [Woman / Man; default female]; Guest look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Lighting [Soft daylight / Golden hour / Night / warm lamps / Clean studio light; default day]; Custom line to say (optional) — Leave empty and we will write a natural line for you

### Travel Destination Vlog
`place-travel-vlog` · 9:16 · 10s · tags: travel, vlog, tourism

An excited traveler vlogs their visit to your destination, selfie-style.

- Photos: Destination photo (optional); Traveler face (optional)
- Fields: Destination — e.g. Kelingking Beach; City / location — e.g. Nusa Penida, Bali; What to show / do — e.g. Turquoise water, cliff viewpoint, local snacks; Traveler [Woman / Man; default female]; Traveler age [20s / 30s–40s / 50+ / Late teens; default young-adult]; Traveler look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Custom line to say (optional) — Leave empty and we will write a natural line for you

### Aerial Destination Reveal 🎙
`place-aerial-reveal` · 16:9 · 10s · tags: aerial, landscape, cinematic

A sweeping aerial camera flight that reveals your destination or property.

- Photos: Place photo (optional)
- Fields: Place / destination — e.g. Padar Island; City / location — e.g. Labuan Bajo, Indonesia; Scenery details — e.g. Three curved bays, pink sand, turquoise sea; Camera flight [Rise up & reveal / Glide forward / Slow orbit / Top-down pull-out; default rise]; Lighting [Soft daylight / Golden hour / Night / warm lamps; default golden]

### Local Shop Owner Promo
`place-shop-owner-promo` · 9:16 · 15s · tags: UMKM, small business, shop

The proud owner welcomes customers into your shop and shares what makes it special.

- Photos: Shop photo; Owner face (optional); Logo
- Fields: Shop name — e.g. Toko Batik Sekar; City / location — e.g. Bali, Indonesia; What you sell / why special — e.g. Handmade batik tulis since 1985, custom orders; Owner [Woman / Man; default female]; Owner age [20s / 30s–40s / 50+ / Late teens; default adult]; Owner look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Custom line to say (optional) — Leave empty and we will write a natural line for you; Call to action — e.g. Check out now, link in bio!

### Gym, Clinic & Salon Promo
`place-service-promo` · 9:16 · 15s · tags: gym, clinic, salon

Energetic promo of your gym, clinic, salon or spa with real customers in action.

- Photos: Place photo; Staff / owner face (optional); Logo
- Fields: Place / business name — e.g. IronHouse Fitness; Business type [Gym / fitness / Beauty / aesthetic clinic / Hair salon / Barbershop / Spa & massage / Dental clinic / Yoga / pilates studio; default gym]; City / location — e.g. Bali, Indonesia; Services / promo — e.g. 24-hour access, personal trainers, 50% off first month; Tone [Excited & energetic / Friendly & casual / Calm & trustworthy / Funny & playful / Elegant & premium / Warm & emotional; default excited]; Call to action — e.g. Check out now, link in bio!

### Event & Wedding Venue 🎙
`place-venue-showcase` · 16:9 · 10s · tags: wedding, venue, event

Elegant cinematic glide through your venue, dressed for a wedding or event.

- Photos: Venue photo; Logo
- Fields: Venue name — e.g. The Glasshouse Ballroom; Event setup [Wedding reception / Outdoor wedding ceremony / Gala dinner / Corporate event / Birthday party; default wedding]; City / location — e.g. Bali, Indonesia; Highlights — e.g. 500 guests, crystal chandeliers, garden terrace; Lighting [Soft daylight / Golden hour / Night / warm lamps; default night]

### Coworking & Office Tour
`place-coworking-tour` · 9:16 · 15s · tags: coworking, office, workspace

A community host gives a quick, upbeat tour of your coworking space or office.

- Photos: Space photo; Host face (optional); Logo
- Fields: Space name — e.g. Hub Kolab Coworking; City / location — e.g. Bali, Indonesia; Highlights — e.g. Fast wifi, free coffee, meeting rooms, rooftop; Host [Woman / Man; default female]; Host look [Southeast Asian / Indonesian, wearing hijab / East Asian / South Asian / Middle Eastern / Caucasian / Black / African / Latino; default southeast-asian]; Custom line to say (optional) — Leave empty and we will write a natural line for you
