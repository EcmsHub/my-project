# Week of 13 to 19 Dec 2026. Writes render2 specs and board documents.
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
S = "../stock/"
posts = []

def add(**p): posts.append(p)

add(id="2026-12-13-ramadan-shoppers-plan-early", date="2026-12-13", pillar="Market pulse", format="IG reel + LinkedIn image",
 title="Ramadan 2027 shoppers are planning earlier", hook="Ramadan 2027 shoppers are planning earlier.",
 reel=[{"clip":S+"v6613924.mp4","start":1,"seconds":3.2,"tag":"Market pulse","headline":"Ramadan 2027\nshoppers are\n*planning earlier.*"},
       {"clip":S+"v6995100.mp4","start":2,"seconds":4,"tag":"The data","headline":"Smaller baskets.\n*More trips.*","body":"Shoppers bought fewer items per order in Ramadan 2026."},
       {"clip":S+"v7568746.mp4","start":2,"seconds":4,"tag":"Timing","headline":"The buying happens\nin the *run-up.*","body":"In Saudi, the pre-Ramadan season starts mid-January."},
       {"clip":S+"v6170313.mp4","start":1,"seconds":4,"tag":"Do this","headline":"Stock your\n*hero products.*","body":"Selling out in the last 10 nights wastes the traffic you paid for."},
       {"clip":S+"v13443885.mp4","start":2,"seconds":4,"tag":"Free planner","headline":"Comment\n*PLAN*","body":"Get our Ramadan 2027 seller planner."}],
 caption="Ramadan 2027 shoppers are planning earlier.\n\nWhat the data says:\nSmaller baskets, more trips per month\nMore buying in the weeks before Ramadan\nPurchases chosen category by category, not by habit\n\nWhat that means for sellers:\nYour hero products need to be live, stocked and ranking by mid-January. Not in week one of Ramadan.\n\nComment PLAN and we'll send our Ramadan 2027 seller planner.\n\n#ramadan2027 #ecommerceksa #ecommerceuae #noonseller #amazonksa #ramadansale #ecommerceegypt #رمضان",
 caption_ar="متسوقين رمضان ٢٠٢٧ بيخططوا بدري.\n\nسلة أصغر، ومرات شراء أكتر، والشراء بيحصل قبل رمضان مش جواه.\n\nيعني منتجاتك الأساسية لازم تكون متاحة ومتخزنة وظاهرة في البحث من نص يناير.\n\nاكتب PLAN وهنبعتلك خطة رمضان ٢٠٢٧.",
 linkedin="Ramadan 2027 shoppers are planning earlier.\n\nWorldpanel's latest analysis of the UAE says households will shop earlier and more selectively. In Ramadan 2026, eCommerce baskets got smaller while trips got more frequent.\n\nIn Saudi, the pre-Ramadan season is expected to start around mid-January.\n\nFor marketplace sellers that changes the plan:\n\nHero SKUs live, stocked and checked in by mid-January.\nBundles and value packs ready, because shoppers are choosing category by category.\nAds warming up before the peak, not during it.\n\nThe brands that wait for Ramadan to start will be buying traffic for products that are already out of stock.\n\nWhen does your Ramadan planning start this year?",
 note="Sources: Khaleej Times on Worldpanel's Ramadan 2027 UAE outlook (smaller baskets, more trips, earlier planning). MDRK Saudi marketing calendar 2027 (pre-Ramadan season from about 15 Jan).")

add(id="2026-12-14-returns-account-health", date="2026-12-14", pillar="Teach", format="IG carousel + LinkedIn image",
 title="Returns season is here: 5 checks for your account health",
 slides=[{"layout":"hero","photo":S+"p6347564.jpg","tag":"Account health","headline":"Returns season\nis *here.*","body":"After the big sales, returns and reviews pile up. 5 checks before they hurt your account."},
   {"layout":"split","photo":S+"p7801865.jpg","tag":"Check 01","num":"01","headline":"Read every\nreturn reason","body":"Wrong size, damaged, not as described. Each one tells you what to fix."},
   {"layout":"split","photo":S+"p6995147.jpg","tag":"Check 02","num":"02","headline":"Fix the\nlisting fast","body":"If \"not as described\" keeps coming back, change the images and bullets this week."},
   {"layout":"split","photo":S+"p6214478.jpg","tag":"Check 03","num":"03","headline":"Watch your\nrates weekly","body":"Order defect and dissatisfaction rates. Check them every week, not when they turn red."},
   {"layout":"split","photo":S+"p6969895.jpg","tag":"Check 04","num":"04","headline":"Answer\nevery review","body":"A calm reply under a bad review sells to the next shopper who reads it."},
   {"layout":"split","photo":S+"p7289731.jpg","tag":"Check 05","num":"05","headline":"Check the\npackaging","body":"Damaged-in-transit returns are a packaging problem, not a product problem."},
   {"layout":"cta","photo":S+"p6347570.jpg","tag":"Free check","headline":"Want us to check\n*your account?*","cta":"Comment HEALTH"}],
 caption="The sale is over. The returns are just starting.\n\nAfter every big sale, returns and reviews pile up. Ignore them and your account health takes the hit right before Ramadan.\n\n5 checks for this week:\n1. Read every return reason\n2. Fix the listing behind repeat reasons\n3. Watch your defect rates weekly\n4. Reply to every review\n5. Check your packaging\n\nComment HEALTH and we'll check one account for free.\n\n#amazonseller #noonseller #accounthealth #ecommercetips #ecommerceksa #ecommerceuae #marketplaceseller #امازون",
 caption_ar="الأوكازيون خلص، والمرتجعات لسه بتبدأ.\n\nبعد أي سيل كبير، المرتجعات والتقييمات بتزيد. ولو اتجاهلتها، صحة حسابك هتتأثر قبل رمضان على طول.\n\n٥ حاجات تراجعها الأسبوع ده:\n١. اقرا سبب كل مرتجع\n٢. صلّح صفحة المنتج اللي بيتكرر سببه\n٣. تابع معدلات العيوب كل أسبوع\n٤. رد على كل تقييم\n٥. راجع التغليف\n\nاكتب HEALTH وهنراجع حساب واحد مجاناً.",
 linkedin="The sale is over. The returns are just starting.\n\nAmazon's own seller forum this month is full of threads about the post-sale returns and reviews surge. It happens every year, and every year some accounts go from green to at risk in a few weeks.\n\nThe pattern we see:\n\nReturn reasons get read too late.\n\"Not as described\" repeats because the listing never changes.\nDefect rates get checked only when they turn red.\nDamaged-in-transit returns get blamed on the product instead of the packaging.\n\nNone of this needs a new tool. It needs someone to read the returns every week and fix what they point to.\n\nWho reads your return reasons, and how often?",
 note="Sources: Amazon Seller Forums, Dec 2026 thread on the post-sale returns and reviews surge. Reddit r/AmazonFBA on catching complaints before a listing is suppressed.")

add(id="2026-12-15-myth-ramadan-starts-in-ramadan", date="2026-12-15", pillar="Myth vs reality", format="IG reel",
 title="Myth: Ramadan sales start in Ramadan", hook="Ramadan sales start in Ramadan?",
 reel=[{"clip":S+"v8484887.mp4","start":2,"seconds":3.2,"tag":"Myth vs reality","headline":"Ramadan sales\nstart in\n*Ramadan?*"},
       {"clip":S+"v7252690.mp4","start":2,"seconds":4,"tag":"Reality","headline":"They start in\n*January.*","body":"In Saudi, the pre-Ramadan season starts mid-January."},
       {"clip":S+"v6342201.mp4","start":1,"seconds":4,"tag":"Stock","headline":"Order it\n*now.*","body":"Imported stock needs weeks to clear and check in."},
       {"clip":S+"v7854922.mp4","start":2,"seconds":4,"tag":"Ads","headline":"Go live\n*before* the peak.","body":"So campaigns learn while clicks are still cheap."},
       {"clip":S+"v6170327.mp4","start":1,"seconds":4,"tag":"Free planner","headline":"Comment\n*PLAN*","body":"Get the full Ramadan 2027 timeline."}],
 caption="Ramadan sales start in Ramadan? Not anymore.\n\nIn Saudi, the pre-Ramadan buying season is expected to start mid-January. Shoppers are planning earlier every year.\n\nSo the real deadlines are:\nStock ordered now\nListings and bundles ready by early January\nAds live before the peak\n\nComment PLAN for the full Ramadan 2027 timeline.\n\n#ramadan2027 #ecommercetips #noonseller #amazonksa #ecommerceksa #mythvsreality #رمضان"),

add(id="2026-12-16-90-days-with-ecomshub", date="2026-12-16", pillar="Proof", format="IG static + LinkedIn image",
 title="What the first 90 days with us look like",
 slides=[{"layout":"glass-list","photo":S+"p6994262.jpg","tag":"How we work","headline":"Your first\n*90 days*\nwith us","body":"No long onboarding. Work starts in week one.",
   "items":[{"title":"Days 1 to 14: audit","text":"Every listing, price, ad and stock level checked against the top competitors."},
            {"title":"Days 15 to 45: fix","text":"Images, titles, content and pricing rebuilt where they leak sales."},
            {"title":"Days 46 to 90: scale","text":"Ads, stock planning and new marketplaces, reported every week."}],"cta":"BOOK A FREE CALL"}],
 caption="What actually happens when a brand starts with us?\n\nDays 1 to 14: audit. Every listing, price, ad and stock level, against the top competitors.\nDays 15 to 45: fix. Images, titles, content and pricing, wherever sales are leaking.\nDays 46 to 90: scale. Ads, stock planning and new marketplaces, with a weekly report.\n\nNo three-month onboarding. Work starts in week one.\n\nBook a free 30-minute call through the link in our bio.\n\n#ecommerceagency #marketplacemanagement #amazonseller #noonseller #ecommerceksa #ecommerceuae #ecommerceegypt #ecomshub",
 caption_ar="إيه اللي بيحصل فعلاً لما براند يبدأ معانا؟\n\nأول أسبوعين: مراجعة كاملة لكل منتج وسعر وإعلان ومخزون.\nمن يوم ١٥ لـ ٤٥: تصليح الصور والعناوين والمحتوى والأسعار.\nمن يوم ٤٦ لـ ٩٠: توسع في الإعلانات والمخزون والمنصات، بتقرير كل أسبوع.\n\nاحجز مكالمة مجانية ٣٠ دقيقة من اللينك في البايو.",
 linkedin="Brands ask us what the first 90 days actually look like. Here it is.\n\nDays 1 to 14: audit.\nEvery listing, price, ad and stock level, side by side with the top three competitors in each category.\n\nDays 15 to 45: fix.\nImages, titles, A+ content and pricing, starting with the SKUs that bring the most traffic and the least sales.\n\nDays 46 to 90: scale.\nAds steered by margin, stock planned against the season, and new marketplaces when the first one is healthy.\n\nEvery week the client gets one page: what changed, what it did, what we do next.\n\nWhat would you want to see in your first 90 days with an agency?",
 note="Process post, no client numbers needed. Based on the services and process on ecomshub.com.")

add(id="2026-12-17-monday-account-review", date="2026-12-17", pillar="Behind the scenes", format="IG reel + LinkedIn image",
 title="Inside our Monday account review", hook="Our Monday account review.",
 reel=[{"clip":S+"v8125750.mp4","start":2,"seconds":3.2,"tag":"Behind the scenes","headline":"Our Monday\n*account review.*"},
       {"clip":S+"v7252690.mp4","start":6,"seconds":4,"tag":"Step 01","headline":"Sales vs\n*last week.*","body":"Every SKU, every marketplace."},
       {"clip":S+"v6170327.mp4","start":3,"seconds":4,"tag":"Step 02","headline":"Buy box and\n*stock levels.*","body":"Who is winning, and what runs out next."},
       {"clip":S+"v7854922.mp4","start":4,"seconds":4,"tag":"Step 03","headline":"Cut ads that\n*don't sell.*","body":"Budget moves to what converts."},
       {"clip":S+"v6339896.mp4","start":1,"seconds":4,"tag":"Step 04","headline":"One page\nfor the *client.*","body":"What changed, and what we do next."},
       {"clip":S+"v8484887.mp4","start":8,"seconds":4,"tag":"Your brand","headline":"Want this\nevery week?\n*Comment REVIEW*"}],
 caption="Every Monday, every client account gets the same review.\n\n1. Sales vs last week, by SKU and marketplace\n2. Buy box and stock levels\n3. Ads that spend without selling get cut\n4. One page for the client: what changed, what's next\n\nIt's not glamorous. It's why accounts don't drift.\n\nComment REVIEW if you want this for your brand.\n\n#behindthescenes #ecommerceagency #amazonseller #noonseller #ecommerceksa #ecommerceuae #ecomshub",
 caption_ar="كل يوم اتنين، كل حساب عندنا بيتراجع بنفس الطريقة.\n\n١. المبيعات مقارنة بالأسبوع اللي فات\n٢. الـ Buy Box والمخزون\n٣. الإعلانات اللي بتصرف ومش بتبيع بتتوقف\n٤. صفحة واحدة للعميل: إيه اللي اتغير وإيه الجاي\n\nاكتب REVIEW لو عايز ده لبراندك.",
 linkedin="Every Monday, every client account gets the same review.\n\nSales against last week, by SKU and by marketplace.\nBuy box status and stock cover for the next four weeks.\nAds that spent without selling get paused, and the budget moves.\nThen one page goes to the client: what changed, what it did, what we do next.\n\nIt takes about an hour per account. It is the least exciting thing we do, and the reason accounts don't quietly drift for a month before anyone notices.\n\nWhat's in your weekly review?",
 note="Behind-the-scenes post based on EcomsHub's reporting and growth intelligence service.")

add(id="2026-12-18-stories-noon-fees-quiz", date="2026-12-18", pillar="Teach", format="IG stories",
 title="Stories: noon fees quiz", ig_none=True,
 caption="Story sequence (posted by hand):\n\n1. Poll: \"Do you know every fee noon charges you?\" Yes / Not really\n2. Quiz: \"Which one can charge you for stock you can't sell?\" Storage on non-saleable stock / Referral fee / Listing fee. Answer: storage on non-saleable stock.\n3. Text: \"One seller tool tracked two noon fee changes in three weeks.\"\n4. Text: \"Saturday we're posting the 3 fees that quietly eat margin.\"\n5. Link sticker to ecomshub.com",
 note="Stories are posted by hand in the Instagram app. The API can't post polls or quiz stickers.")

add(id="2026-12-19-noon-fees-margin", date="2026-12-19", pillar="Lead magnet", format="IG carousel + LinkedIn image",
 title="The noon fees that quietly eat your margin",
 slides=[{"layout":"hero","photo":S+"p7363147.jpg","tag":"Margin check","headline":"The fees that\nquietly eat\n*your margin.*","body":"On noon, the referral fee is only the start."},
   {"layout":"stat","photo":S+"p6994262.jpg","tag":"Why now","stat":"2x","headline":"Fee changes in\nthree weeks","body":"One seller tool tracked noon changing rates twice. A price sheet kept by hand falls behind fast."},
   {"layout":"split","photo":S+"p6348050.jpg","tag":"Fee 01","num":"01","headline":"Storage on\nunsellable stock","body":"Non-saleable stock held over 30 days is charged by volume."},
   {"layout":"split","photo":S+"p6994165.jpg","tag":"Fee 02","num":"02","headline":"Return\nadmin fees","body":"Returns for reasons the seller controls carry a fee. Fix the reasons, cut the fee."},
   {"layout":"split","photo":S+"p6170408.jpg","tag":"Fee 03","num":"03","headline":"Removal\ndeadlines","body":"Miss the monthly removal cutoff and aged stock keeps charging."},
   {"layout":"cta","photo":S+"p5860937.jpg","tag":"Free checklist","headline":"Get our\n*noon fee checklist*","cta":"Comment FEES"}],
 caption="On noon, the referral fee is only the start.\n\nThree fees that quietly eat margin:\n1. Storage on non-saleable stock held over 30 days\n2. Return admin fees on seller-caused returns\n3. Aged stock that keeps charging because the removal cutoff was missed\n\nAnd the rates move. One seller tool tracked two noon fee changes in three weeks.\n\nComment FEES and we'll send our noon fee checklist.\n\n#noonseller #noonuae #noonksa #ecommercetips #ecommerceuae #ecommerceksa #sellerfees #نون",
 caption_ar="على نون، عمولة البيع مش كل حاجة.\n\n٣ رسوم بتاكل هامش الربح من غير ما تحس:\n١. تخزين المخزون اللي مش قابل للبيع بعد ٣٠ يوم\n٢. رسوم إدارة المرتجعات اللي سببها البائع\n٣. المخزون القديم اللي بيفضل يتحاسب لأن ميعاد سحبه فات\n\nاكتب FEES وهنبعتلك قائمة رسوم نون.",
 linkedin="On noon, the referral fee is only the start.\n\nThe fees that move a brand's margin the most are often the quiet ones:\n\nStorage on non-saleable stock held past 30 days.\nReturn administration on returns the seller could have prevented.\nAged stock that keeps charging because a removal request missed the monthly cutoff.\n\nAnd the rates themselves move. One seller tool tracked noon changing them twice in three weeks, which means a fee sheet kept by hand is out of date almost as soon as it is saved.\n\nWe check every client's fee lines monthly against the current rate card.\n\nWhen did you last check yours?",
 note="Source: ecomsellertool.com noon fee guide (non-saleable storage, return administration fee, removal deadline, two rate changes in three weeks). Check the current noon rate card before publishing.")

os.makedirs(os.path.join(ROOT, "specs"), exist_ok=True)
for p in posts:
    if p.get("ig_none"): continue
    spec = {"id": p["id"]}
    if "slides" in p: spec["slides"] = p["slides"]
    if "reel" in p: spec["reel"] = {"scenes": p["reel"]}
    json.dump(spec, open(os.path.join(ROOT, "specs", p["id"] + ".json"), "w"), indent=1, ensure_ascii=False)
json.dump(posts, open(os.path.join(HERE, "2026-12-13.json"), "w"), indent=1, ensure_ascii=False)
print(len(posts), "posts")
