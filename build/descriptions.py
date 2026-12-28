"""Product descriptions: the SHORT line under the rating (both versions of the
product page) and the LONG panel further down (White version only).

DRAFT COPY, NOT THE CLIENT'S. catalog.json carries no description for any
product, so every line here was written in-house (Ahmed, 2026-12-28: "add a
long description other than the short one"; short lines added the same day)
and needs Jaad's sign-off.

It is kept to what the product NAME supports: how the ingredient tastes and
what it is commonly used for. Deliberately absent, because nobody at Jaad has
stated them: origin, ingredient lists of the blends, nutrition or health
claims, "no additives", and any figure. Keep it that way when editing.

Each string is an (Arabic, English) pair, so the page (Arabic source) and the
English dictionary (i18n.py reads dictionary()) cannot drift apart.

SHORT[id] = one or two sentences. Product 1 is absent on purpose: its short
description is DESCRIPTION in pages/product.py.
LONG[id] = (heading, opening paragraph, [three points])
CLOSING[category] = the second paragraph, shared by the category
"""

SHORT = {
    2: ("بن وسط التحميص بمذاق متوازن وقوام متوسط، يناسب فنجان كل يوم.",
        "Medium-roasted coffee with a balanced taste and a medium body, made for your everyday cup."),
    3: ("بن غامق التحميص بنكهة عميقة وقوام ممتلئ، لمن يفضل قهوته قوية.",
        "Dark-roasted coffee with a deep flavour and a full body, for those who prefer a strong cup."),
    4: ("بن فاتح التحميص محوج بالحبهان، خفيف القوام وغني بالرائحة.",
        "Light-roasted coffee with cardamom, light in body and rich in aroma."),
    5: ("بن وسط التحميص محوج بالحبهان، بتوازن واضح بين القهوة والتحويجة.",
        "Medium-roasted coffee with cardamom, with a clear balance between coffee and spice."),
    6: ("بن غامق التحميص محوج بالحبهان، بنكهة قوية ورائحة دافئة.",
        "Dark-roasted coffee with cardamom, with a strong flavour and a warm aroma."),
    7: ("قهوة إسبريسو بنكهة مركزة وقوام غني، تشربها وحدها أو مع الحليب.",
        "Espresso with a concentrated flavour and a rich body, to drink straight or with milk."),
    8: ("كاجو بمذاق كريمي مائل للحلاوة وقوام ناعم، للتسالي والطبخ.",
        "Cashews with a creamy, slightly sweet taste and a soft bite, for snacking and cooking."),
    9: ("بندق بمذاق دافئ وقرمشة واضحة، رائع مع الشوكولاتة والقهوة.",
        "Hazelnuts with a warm taste and a clear crunch, wonderful with chocolate and coffee."),
    10: ("فستق بمذاق مميز ولون أخضر، للضيافة ولتزيين الحلويات الشرقية.",
         "Pistachios with a distinctive taste and a green colour, for hosting and for topping oriental sweets."),
    11: ("لوز بمذاق هادئ وقرمشة واضحة، يناسب التسالي والسلطات والمخبوزات.",
         "Almonds with a mild taste and a clear crunch, for snacking, salads and baking."),
    12: ("عين جمل بمذاق غني ومرارة خفيفة، يتناغم مع العسل والتمر.",
         "Walnuts with a rich taste and a slight bitterness, a natural match for honey and dates."),
    13: ("شطة تضيف الحرارة واللون لأطباقك، من الكشري والفول إلى التتبيلات.",
         "Chili that brings heat and colour to your dishes, from koshari and ful to marinades."),
    14: ("كركم بلون ذهبي ونكهة ترابية دافئة، للأرز والشوربة والدواجن.",
         "Turmeric with a golden colour and a warm, earthy flavour, for rice, soup and poultry."),
    15: ("جنزبيل بنكهة حارة ومنعشة، للمشروبات الساخنة والتتبيلات والمخبوزات.",
         "Ginger with a spicy, refreshing flavour, for hot drinks, marinades and baking."),
    16: ("كسبرة بنكهة دافئة مائلة للحمضيات، أساسية للملوخية والبامية.",
         "Coriander with a warm, slightly citrusy flavour, essential for molokhia and okra."),
    17: ("جوزة الطيب برائحة دافئة مائلة للحلاوة، للبشاميل والحلويات.",
         "Nutmeg with a warm, slightly sweet aroma, for béchamel and desserts."),
    18: ("قرفة بمذاق دافئ مائل للحلاوة، للمشروبات الساخنة والأرز باللبن والمخبوزات.",
         "Cinnamon with a warm, slightly sweet taste, for hot drinks, rice pudding and baking."),
    19: ("بابريكا بلون أحمر جذاب ونكهة أهدأ من الشطة، للدواجن والبطاطس.",
         "Paprika with an inviting red colour and a milder flavour than chili, for chicken and potatoes."),
    20: ("فلفل أسود بنكهة حادة ورائحة واضحة، يناسب أغلب الأطباق المالحة.",
         "Black pepper with a sharp flavour and a clear aroma, at home in most savoury dishes."),
    21: ("حبهان برائحة عطرية مميزة، للقهوة والشاي والأرز والحلويات.",
         "Cardamom with a distinctive fragrance, for coffee, tea, rice and sweets."),
    22: ("قرنفل برائحة قوية ودافئة، للمشروبات الساخنة واللحوم والأرز المبهر.",
         "Cloves with a strong, warm aroma, for hot drinks, meat and spiced rice."),
    23: ("كمون بنكهة ترابية دافئة، أساسي للفول والكشري والسمك.",
         "Cumin with a warm, earthy flavour, essential for ful, koshari and fish."),
    24: ("خلطة بهارات متوازنة للحوم، للكفتة والمشويات والطواجن.",
         "A balanced spice blend for meat, made for kofta, grills and tagines."),
    25: ("خلطة بهارات للدواجن تعطيها نكهة ولوناً شهياً، في الفرن أو على الشواية.",
         "A spice blend that gives chicken flavour and an appetising colour, in the oven or on the grill."),
    26: ("خلطة بهارات للأسماك تكمل طعمها، للقلي والشوي والصيادية.",
         "A spice blend that completes the taste of fish, for frying, grilling and sayadeya."),
}

CLOSING = {
    "Coffee": (
        "قدّمها سادة أو مع قطعة حلو، واحفظ العبوة محكمة الغلق بعيداً عن الرطوبة والحرارة وأشعة الشمس لتبقى الرائحة كما هي من أول فنجان.",
        "Serve it on its own or with something sweet, and keep the pack tightly closed, away from moisture, heat and sunlight, so the aroma stays the way it was in the first cup."),
    "Nuts": (
        "قدّم المكسرات للضيوف أو احتفظ بعبوة قريبة منك خلال اليوم، واحفظها محكمة الغلق بعيداً عن الرطوبة والحرارة لتبقى القرمشة كما هي.",
        "Serve the nuts to guests or keep a pack close by during the day, and store it tightly closed, away from moisture and heat, to protect the crunch."),
    "Spices": (
        "ابدأ بكمية بسيطة ثم زد حسب ذوقك، واحفظ العبوة محكمة الغلق بعيداً عن الرطوبة والحرارة وأشعة الشمس لتحافظ على لونها ورائحتها.",
        "Start with a little and add more to taste, and keep the pack tightly closed, away from moisture, heat and sunlight, to protect its colour and aroma."),
}

LONG = {
    1: (("بداية هادئة لليوم", "A gentle start to the day"),
        ("التحميص الفاتح يترك للبن نكهته الأصلية، فتحصل على فنجان خفيف القوام ومشرق المذاق، بمرارة أقل من التحميص الوسط والغامق.",
         "A light roast lets the bean speak for itself, giving you a light-bodied, bright cup with less bitterness than a medium or dark roast."),
        [("قوام خفيف ومذاق مشرق", "Light body and a bright taste"),
         ("بن سادة بدون حبهان", "Plain coffee, without cardamom"),
         ("مناسب لفنجان الصباح", "Well suited to a morning cup")]),
    2: (("التوازن في كل فنجان", "Balance in every cup"),
        ("التحميص الوسط يجمع بين نكهة البن الواضحة وقوام أكثر امتلاءً، فلا هو خفيف جداً ولا شديد المرارة. اختيار سهل يناسب أغلب الأذواق.",
         "A medium roast brings together clear coffee flavour and a fuller body, neither too light nor too bitter. An easy choice that suits most tastes."),
        [("مذاق متوازن وقوام متوسط", "Balanced taste and a medium body"),
         ("بن سادة بدون حبهان", "Plain coffee, without cardamom"),
         ("مناسب لأي وقت من اليوم", "Good at any time of day")]),
    3: (("لمحبي الفنجان القوي", "For those who like it strong"),
        ("التحميص الغامق يعطي البن نكهة عميقة وقواماً ممتلئاً ومرارة واضحة تبقى بعد آخر رشفة. فنجان لمن يحب قهوته قوية وصريحة.",
         "A dark roast gives the coffee a deep flavour, a full body and a clear bitterness that lingers after the last sip. A cup for those who like their coffee bold."),
        [("نكهة عميقة وقوام ممتلئ", "Deep flavour and a full body"),
         ("بن سادة بدون حبهان", "Plain coffee, without cardamom"),
         ("يحتفظ بمذاقه مع الحليب", "Holds its flavour with milk")]),
    4: (("خفة البن ودفء الحبهان", "Light coffee, warm cardamom"),
        ("بن فاتح التحميص يلتقي مع الحبهان، فيبقى الفنجان خفيفاً ومشرقاً بينما تضيف التحويجة رائحة دافئة تسبق الرشفة الأولى.",
         "Light-roasted coffee meets cardamom: the cup stays light and bright, while the spice adds a warm aroma that arrives before the first sip."),
        [("قوام خفيف ورائحة عطرية", "Light body and a fragrant aroma"),
         ("محوج بالحبهان", "Blended with cardamom"),
         ("مناسب لاستقبال الضيوف", "Lovely for welcoming guests")]),
    5: (("الفنجان المحوج كما تحبه", "Spiced coffee, just as you like it"),
        ("تحميص وسط متوازن مع لمسة حبهان واضحة، فلا تطغى التحويجة على البن ولا يخفيها. مذاق مألوف يناسب قهوة كل يوم.",
         "A balanced medium roast with a clear touch of cardamom, where neither the spice nor the coffee hides the other. A familiar taste for everyday coffee."),
        [("توازن بين البن والحبهان", "Coffee and cardamom in balance"),
         ("محوج بالحبهان", "Blended with cardamom"),
         ("مناسب لأي وقت من اليوم", "Good at any time of day")]),
    6: (("قوة البن وعطر الحبهان", "Bold coffee, fragrant cardamom"),
        ("نكهة التحميص الغامق العميقة مع رائحة الحبهان الدافئة، في فنجان قوي يناسب جلسة ما بعد الغداء ومن يحب قهوته محوجة وثقيلة.",
         "The deep flavour of a dark roast with the warm aroma of cardamom, in a strong cup made for after lunch and for anyone who likes their coffee spiced and full."),
        [("نكهة عميقة وقوام ممتلئ", "Deep flavour and a full body"),
         ("محوج بالحبهان", "Blended with cardamom"),
         ("مثالي بعد الوجبات", "Ideal after a meal")]),
    7: (("فنجان صغير ونكهة مركزة", "A small cup, a concentrated flavour"),
        ("الإسبريسو هو القهوة في أكثر صورها تركيزاً: رشفات قليلة بنكهة قوية وقوام غني. اشربه وحده، أو اجعله أساساً لمشروبات القهوة بالحليب.",
         "Espresso is coffee at its most concentrated: a few sips with a strong flavour and a rich body. Drink it straight, or make it the base of your milk drinks."),
        [("نكهة مركزة وقوام غني", "Concentrated flavour and a rich body"),
         ("أساس للاتيه والكابتشينو", "A base for lattes and cappuccinos"),
         ("مناسب للقهوة المثلجة", "Works well for iced coffee")]),
    8: (("نعومة تذوب مع كل قضمة", "Buttery in every bite"),
        ("الكاجو من أنعم المكسرات قواماً، بمذاق كريمي مائل للحلاوة يجعله من أول ما ينتهي على المائدة. ويضيف قواماً غنياً للصلصات وأطباق الأرز.",
         "Cashews are among the softest nuts, with a creamy, slightly sweet taste that makes them the first to disappear from the table. They also add richness to sauces and rice dishes."),
        [("مذاق كريمي مائل للحلاوة", "Creamy, slightly sweet taste"),
         ("قوام ناعم وسهل المضغ", "Soft and easy to bite"),
         ("مناسب للتسالي والطبخ", "For snacking and for cooking")]),
    9: (("رفيق الشوكولاتة الأول", "Chocolate's best companion"),
        ("للبندق مذاق دافئ وعميق يعرفه كل من يحب الحلويات. تناوله كما هو، أو أضفه إلى الكيك والبسكويت ليعطيها قرمشة ونكهة واضحة.",
         "Hazelnuts have a warm, deep taste that anyone with a sweet tooth will recognise. Eat them as they are, or add them to cakes and biscuits for crunch and a clear flavour."),
        [("مذاق دافئ وقرمشة واضحة", "Warm taste and a clear crunch"),
         ("مثالي مع الشوكولاتة والقهوة", "Perfect with chocolate and coffee"),
         ("مناسب للتسالي والخبز", "For snacking and for baking")]),
    10: (("لون ومذاق لا يخطئهما أحد", "A colour and taste you can't mistake"),
         ("الفستق بلونه الأخضر ومذاقه المميز حاضر دائماً في الحلويات الشرقية. قدّمه وحده للضيوف، أو انثره على الكنافة والبسبوسة والآيس كريم.",
          "With its green colour and distinctive taste, pistachio is always at home in oriental sweets. Serve it on its own to guests, or scatter it over kunafa, basbousa and ice cream."),
         [("مذاق مميز ولون أخضر", "Distinctive taste and a green colour"),
          ("لمسة أخيرة للحلويات الشرقية", "A finishing touch for oriental sweets"),
          ("مناسب للتسالي والضيافة", "For snacking and for hosting")]),
    11: (("بسيط ويناسب كل شيء", "Simple, and good with everything"),
         ("اللوز بقرمشته ومذاقه الهادئ يناسب كل الأوقات: حفنة منه مع القهوة، أو إضافة إلى السلطات والأرز، أو لمسة أخيرة على الكيك والحلويات.",
          "With its crunch and mild taste, almond suits any moment: a handful with coffee, an addition to salads and rice, or a finishing touch on cakes and desserts."),
         [("مذاق هادئ وقرمشة واضحة", "Mild taste and a clear crunch"),
          ("يناسب الحلو والمالح", "Works with sweet and savoury"),
          ("مناسب للتسالي والخبز", "For snacking and for baking")]),
    12: (("طابع غني ومختلف", "Rich, with a character of its own"),
         ("لعين الجمل مذاق غني مع مرارة خفيفة تميزه عن باقي المكسرات. يتناغم مع العسل والتمر والجبن، ويعطي الكيك والحلويات قواماً أجمل.",
          "Walnuts have a rich taste with a slight bitterness that sets them apart from other nuts. They pair well with honey, dates and cheese, and give cakes and desserts a better texture."),
         [("مذاق غني بمرارة خفيفة", "Rich taste with a slight bitterness"),
          ("يتناغم مع العسل والتمر", "Pairs well with honey and dates"),
          ("مناسب للتسالي والخبز", "For snacking and for baking")]),
    13: (("الحرارة على ذوقك", "Heat, the way you like it"),
         ("الشطة تضيف حرارة واضحة ولوناً دافئاً لأي طبق. رشة بسيطة تكفي لتغيير طعم الكشري أو الفول أو الصلصات والتتبيلات.",
          "Chili adds clear heat and a warm colour to any dish. A small pinch is enough to change a plate of koshari or ful, a sauce or a marinade."),
         [("حرارة واضحة ولون دافئ", "Clear heat and a warm colour"),
          ("مناسبة للكشري والفول", "Great on koshari and ful"),
          ("تضاف للصلصات والتتبيلات", "Add to sauces and marinades")]),
    14: (("لون ذهبي ونكهة دافئة", "Golden colour, warm flavour"),
         ("الكركم يعطي الطعام لونه الذهبي المعروف مع نكهة ترابية دافئة. أضفه إلى الأرز والشوربة والدواجن، أو امزجه مع الحليب الدافئ.",
          "Turmeric gives food its well-known golden colour along with a warm, earthy flavour. Add it to rice, soup and poultry, or stir it into warm milk."),
         [("لون ذهبي طبيعي للأطباق", "A natural golden colour for your dishes"),
          ("نكهة ترابية دافئة", "Warm, earthy flavour"),
          ("مناسب للأرز والشوربة والدواجن", "For rice, soup and poultry")]),
    15: (("لسعة منعشة ودافئة", "Fresh, warm and lively"),
         ("للجنزبيل نكهة حارة ومنعشة في الوقت نفسه، تنتقل بسهولة بين المشروبات الساخنة والأطباق المالحة والمخبوزات.",
          "Ginger is spicy and refreshing at once, and moves easily between hot drinks, savoury dishes and baking."),
         [("نكهة حارة ومنعشة", "Spicy, refreshing flavour"),
          ("مناسب للمشروبات الساخنة", "Lovely in hot drinks"),
          ("يضاف للتتبيلات والمخبوزات", "Add to marinades and baking")]),
    16: (("سر التقلية المصرية", "The secret of Egyptian ta'leya"),
         ("الكسبرة مع الثوم هي الرائحة التي تعرف بها الملوخية قبل أن تصل إلى المائدة. نكهتها الدافئة المائلة للحمضيات تناسب الخضار واللحوم والبقوليات.",
          "Coriander with garlic is the aroma that announces molokhia before it reaches the table. Its warm, slightly citrusy flavour suits vegetables, meat and pulses."),
         [("نكهة دافئة مائلة للحمضيات", "Warm, slightly citrusy flavour"),
          ("أساسية للملوخية والبامية", "Essential for molokhia and okra"),
          ("تتناغم مع الثوم والكمون", "Pairs well with garlic and cumin")]),
    17: (("رشة صغيرة وأثر كبير", "A small pinch goes a long way"),
         ("جوزة الطيب من التوابل القوية التي تكفي منها رشة صغيرة. رائحتها الدافئة المائلة للحلاوة تكمل البشاميل والبطاطس المهروسة والحلويات.",
          "Nutmeg is a strong spice, and a small pinch is all you need. Its warm, slightly sweet aroma completes béchamel, mashed potatoes and desserts."),
         [("رائحة دافئة مائلة للحلاوة", "Warm, slightly sweet aroma"),
          ("اللمسة الأخيرة للبشاميل", "The finishing touch for béchamel"),
          ("تناسب الحلو والمالح", "Suits both sweet and savoury")]),
    18: (("رائحة البيت الدافئ", "The smell of a warm home"),
         ("القرفة بمذاقها الدافئ المائل للحلاوة تنقلك من كوب ساخن في الشتاء إلى صينية أرز باللبن أو كيك خارج من الفرن.",
          "With its warm, slightly sweet taste, cinnamon takes you from a hot cup in winter to a dish of rice pudding or a cake fresh from the oven."),
         [("مذاق دافئ مائل للحلاوة", "Warm, slightly sweet taste"),
          ("مناسبة للمشروبات الساخنة", "Great in hot drinks"),
          ("تضاف للأرز باللبن والمخبوزات", "Add to rice pudding and baking")]),
    19: (("لون دافئ بدون حرارة عالية", "Warm colour without the fierce heat"),
         ("البابريكا تعطي الأطباق لوناً أحمر جذاباً ونكهة فلفل أهدأ من الشطة. مثالية للدواجن والبطاطس وكل ما يدخل الفرن أو الشواية.",
          "Paprika gives dishes an inviting red colour and a pepper flavour milder than chili. Ideal for chicken, potatoes and anything headed for the oven or the grill."),
         [("لون أحمر جذاب", "An inviting red colour"),
          ("نكهة أهدأ من الشطة", "Milder than chili"),
          ("مناسبة للدواجن والبطاطس", "For chicken and potatoes")]),
    20: (("على كل مائدة", "On every table"),
         ("الفلفل الأسود هو أول ما نمد إليه أيدينا بعد الملح. نكهته الحادة ورائحته الواضحة تكمل اللحوم والبيض والشوربة والسلطات دون أن تخفي طعمها.",
          "Black pepper is the first thing we reach for after salt. Its sharp flavour and clear aroma complete meat, eggs, soup and salads without hiding their taste."),
         [("نكهة حادة ورائحة واضحة", "Sharp flavour and a clear aroma"),
          ("يناسب أغلب الأطباق المالحة", "Suits most savoury dishes"),
          ("يضاف أثناء الطهي أو عند التقديم", "Add while cooking or at the table")]),
    21: (("عطر القهوة والأرز", "The scent of coffee and rice"),
         ("للحبهان رائحة عطرية لا تشبه غيرها، تجدها في فنجان القهوة المحوج وفي شوربة اللحم والأرز المبهر، وكذلك في الحلويات الشرقية.",
          "Cardamom has a fragrance like no other. You'll find it in a cup of spiced coffee, in meat broth and spiced rice, and in oriental sweets too."),
         [("رائحة عطرية مميزة", "A distinctive fragrance"),
          ("مثالي مع القهوة والشاي", "Perfect with coffee and tea"),
          ("يضاف للشوربة والأرز والحلويات", "Add to broth, rice and sweets")]),
    22: (("نكهة قوية ودفء واضح", "Strong flavour, unmistakable warmth"),
         ("القرنفل من أقوى التوابل رائحة، والقليل منه يكفي. يضيف دفئاً للمشروبات الساخنة، وعمقاً لأطباق اللحم والأرز المبهر.",
          "Cloves are one of the most aromatic spices, and a little is enough. They add warmth to hot drinks and depth to meat dishes and spiced rice."),
         [("رائحة قوية ودافئة", "Strong, warm aroma"),
          ("مناسب للمشروبات الساخنة", "Lovely in hot drinks"),
          ("يضاف للحوم والأرز المبهر", "Add to meat and spiced rice")]),
    23: (("أساس المطبخ المصري", "A staple of the Egyptian kitchen"),
         ("من الفول والكشري إلى السمك والكفتة، يكاد لا يخلو طبق مصري من الكمون. نكهته الترابية الدافئة تعطي الطعام طابعه المألوف.",
          "From ful and koshari to fish and kofta, there is hardly an Egyptian dish without cumin. Its warm, earthy flavour gives food its familiar character."),
         [("نكهة ترابية دافئة", "Warm, earthy flavour"),
          ("أساسي للفول والكشري والسمك", "Essential for ful, koshari and fish"),
          ("يتناغم مع الليمون والثوم", "Pairs well with lemon and garlic")]),
    24: (("تتبيلة اللحم في خطوة واحدة", "Seasoned meat in one step"),
         ("خلطة بهارات متوازنة للحوم، توفر عليك تجميع التوابل واحدة تلو الأخرى. استخدمها مع الكفتة واللحم المشوي والطواجن والصواني.",
          "A balanced spice blend for meat that saves you from gathering spices one by one. Use it with kofta, grilled meat, tagines and oven trays."),
         [("خلطة جاهزة للحوم", "A ready blend for meat"),
          ("مناسبة للكفتة والمشويات", "Great for kofta and grills"),
          ("تضاف للطواجن والصواني", "Add to tagines and oven trays")]),
    25: (("فراخ بطعم يجمع العيلة", "Chicken that brings everyone together"),
         ("خلطة بهارات للدواجن تعطيها نكهة ولوناً شهياً، سواء في الفرن أو على الشواية أو في المقلاة. تبّل الفراخ قبل الطهي بوقت كافٍ لتتشرب النكهة.",
          "A spice blend for poultry that gives it flavour and an appetising colour, whether in the oven, on the grill or in the pan. Season the chicken well ahead of cooking so it takes on the flavour."),
         [("خلطة جاهزة للدواجن", "A ready blend for poultry"),
          ("مناسبة للفرن والشواية", "For the oven and the grill"),
          ("تمتزج مع الزبادي أو الليمون", "Mixes well with yoghurt or lemon")]),
    26: (("نكهة البحر على أصولها", "Fish, seasoned the right way"),
         ("خلطة بهارات للأسماك تكمل طعمها ولا تخفيه. تبّل بها السمك قبل القلي أو الشوي، أو أضفها إلى صينية السمك والأرز الصيادية.",
          "A spice blend for fish that completes its taste without hiding it. Season fish before frying or grilling, or add it to a fish tray and sayadeya rice."),
         [("خلطة جاهزة للأسماك", "A ready blend for fish"),
          ("مناسبة للقلي والشوي", "For frying and grilling"),
          ("تتناغم مع الثوم والليمون", "Pairs well with garlic and lemon")]),
}


def short_description(p):
    """The Arabic short line, or "" if unwritten."""
    return SHORT.get(p.get("id"), ("",))[0]


def long_description(p):
    """(heading, [paragraphs], [points]) in Arabic, or None if unwritten."""
    entry = LONG.get(p.get("id"))
    if not entry:
        return None
    heading, opening, points = entry
    paras = [opening[0]]
    if p.get("category") in CLOSING:
        paras.append(CLOSING[p["category"]][0])
    return heading[0], paras, [ar for ar, _ in points]


def dictionary():
    """{arabic: english} for i18n.py. Fails on one Arabic line, two Englishes."""
    pairs = list(SHORT.values()) + list(CLOSING.values())
    for heading, opening, points in LONG.values():
        pairs += [heading, opening, *points]
    out = {}
    for ar, en in pairs:
        if out.setdefault(ar, en) != en:
            raise ValueError(f"two English versions for: {ar}")
    return out
