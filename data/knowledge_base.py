"""
This file acts as the primary knowledge base for the Sikkim Tourism chatbot.
It contains predefined categories and their associated keywords and responses.
In a future update or scalable scenario, this could be replaced by a database (SQL/NoSQL)
or augmented with an LLM (Large Language Model) integration.
"""

KNOWLEDGE_BASE = {
    # ---------------- SEASON & WEATHER ----------------
    "best_time": {
        "keywords": ["best time", "when to visit", "season", "months", "spring", "autumn", "good time"],
        "response": "The best time to visit Sikkim is during Spring (March to May) for blooming rhododendrons and pleasant weather, or Autumn (October to mid-December) for clear blue skies and the best views of Mt. Kanchenjunga."
    },
    "winter": {
        "keywords": ["winter", "snow", "december", "january", "february", "cold"],
        "response": "Winters in Sikkim (December to February) are magical but very cold. You can find snow in Tsomgo Lake, Nathula, and Yumthang. However, Gurudongmar and some higher passes might be closed due to heavy snow blockages."
    },
    "monsoon": {
        "keywords": ["monsoon", "rain", "july", "august", "september", "summer", "landslide"],
        "response": "Monsoon season (July to September) brings heavy rainfall to Sikkim, making paths slippery and increasing the risk of landslides. It's generally less recommended for travel, though the waterfalls and tea gardens look extremely lush and beautiful."
    },
    
    # ---------------- REGIONAL EXPLORATION ----------------
    "east_sikkim": {
        "keywords": ["east sikkim", "gangtok", "tsomgo", "nathula", "changu", "zuluk", "silk route", "baba mandir"],
        "response": "East Sikkim is the most visited region, featuring the capital Gangtok, the beautiful Tsomgo (Changu) Lake, the historic Nathula Pass (Indo-China border), Baba Mandir, and the scenic old Silk Route including Zuluk."
    },
    "north_sikkim": {
        "keywords": ["north sikkim", "lachen", "lachung", "yumthang", "gurudongmar", "kala patthar", "zero point"],
        "response": "North Sikkim is renowned for extreme high-altitude landscapes. Must-visit places include Lachen, Lachung, the vivid Yumthang Valley (Valley of Flowers), Zero Point, and the sacred Gurudongmar Lake (17,800 ft). Note: Special permit required."
    },
    "west_sikkim": {
        "keywords": ["west sikkim", "pelling", "yuksom", "khecheopalri", "goechala", "rabdentse", "sky walk"],
        "response": "West Sikkim is culturally rich and offers the closest views of Mt. Kanchenjunga. Highlights include Pelling (and the Glass Skywalk), the ruins of Rabdentse, the sacred Khecheopalri Lake, and Yuksom, which is the base for the famous Goechala Trek."
    },
    "south_sikkim": {
        "keywords": ["south sikkim", "namchi", "ravangla", "temi", "tea garden", "chardham", "samdruptse", "buddha park"],
        "response": "South Sikkim is famous for its religious and cultural monuments. You must visit the Buddha Park in Ravangla, Siddhesvara Dham (Chardham) in Namchi, Samdruptse Hill, and the lush green Temi Tea Estate (Sikkim's only tea garden)."
    },

    # ---------------- LOGISTICS & PLANNING ----------------
    "permits": {
        "keywords": ["permit", "inner line permit", "ilp", "restricted area permit", "rap", "nathula pass permit", "documents", "passport", "visa"],
        "response": "Indian nationals need special Protected Area Permits (PAP) for Tsomgo/Nathula and North Sikkim, usually arranged by registered travel agents. Foreigners need an Inner Line Permit (ILP) to enter Sikkim, and extreme border areas like Nathula/Gurudongmar are closed to them altogether."
    },
    "transport": {
        "keywords": ["transport", "how to reach", "travel", "njp", "bagdogra", "taxi", "bus", "train", "flight", "pakyong", "cab", "siliguri"],
        "response": "By Air: Fly to Bagdogra (IXB) in WB or Pakyong (PYG) in Sikkim. By Train: New Jalpaiguri (NJP) is the main railhead. From NJP/Bagdogra, it's a 4-5 hour drive to Gangtok. Private cabs, shared sumos, and SNT buses are readily available from Siliguri/NJP."
    },
    "hotels": {
        "keywords": ["hotel", "stay", "accommodation", "resort", "where to stay", "homestay", "hostel"],
        "response": "Sikkim has diverse stays! Opt for premium resorts or budget hotels near MG Marg in Gangtok, eco-friendly homestays in villages like Dzongu or Kewzing for an authentic rural experience, and cozy guesthouses in Lachen/Lachung."
    },
    "budget": {
        "keywords": ["budget", "cost", "money", "expensive", "cheap", "average", "price"],
        "response": "A budget trip using shared cabs and homestays costs ₹1,500-₹2,000/day. A mid-range trip with 3-star hotels and private transport is ₹4,000-₹6,000/day. North Sikkim packages (2N/3D) usually cost around ₹3,000-₹4,500 per person on a sharing basis."
    },
    "itinerary": {
        "keywords": ["itinerary", "plan", "days", "trip", "tour", "3-day", "4-day", "5-day", "week"],
        "response": "For 5 Days: Day 1- Gangtok Arrival. Day 2- Tsomgo & Nathula. Day 3- Transfer to Lachen. Day 4- Gurudongmar & Lachung transfer. Day 5- Yumthang & return to Gangtok.\nFor a relaxed trip, substitute North Sikkim with Pelling & Ravangla."
    },

    # ---------------- CULTURE, FOOD & ACTIVITIES ----------------
    "local_food": {
        "keywords": ["food", "eat", "dishes", "momo", "thukpa", "traditional", "cuisine", "veg", "beer", "tongba", "restaurant"],
        "response": "Sikkimese cuisine is mostly organic! Try Momos, Thukpa (noodle soup), Sha Phaley (fried meat pie), Kinema (fermented soy), and Gundruk (fermented leafy greens). Don't miss 'Tongba'—a warm, local millet beer sipped through a bamboo straw."
    },
    "adventure": {
        "keywords": ["adventure", "trekking", "trek", "rafting", "paragliding", "biking", "camping", "goechala", "sandakphu"],
        "response": "Adventure lovers have much to do: Trekking (Goechala, Dzongri, Kanchenjunga Base Camp), River Rafting on the Teesta river, Paragliding over Gangtok valleys, and Mountain Biking across the scenic Himalayan trails."
    },
    "culture_and_festivals": {
        "keywords": ["culture", "festival", "monastery", "religion", "losar", "buddhism", "people", "tradition"],
        "response": "Sikkim has a rich blend of Lepcha, Bhutia, and Nepali cultures. Key monasteries include Rumtek, Pemayangtse, and Enchey. Major festivals are Losar (Tibetan New Year), Saga Dawa, and Pang Lhabsol with vibrant mask dances."
    },
    "shopping": {
        "keywords": ["shopping", "buy", "souvenir", "market", "handicraft", "mg marg", "lal bazaar", "mall"],
        "response": "MG Marg in Gangtok is the premier shopping street. For local items, visit Lal Bazaar or the Directorate of Handicrafts & Handlooms. Buy Tibetan Thangka paintings, prayer wheels, local tea, singing bowls, and Sikkim's famous fruit wines."
    },

    # ---------------- SPECIFIC TRAVEL PREFERENCES ----------------
    "couple_honeymoon": {
        "keywords": ["couple", "honeymoon", "romantic", "wife", "husband", "marriage"],
        "response": "Sikkim is a dream honeymoon destination. Couples love the luxury resorts in Gangtok and Pelling. Pelling is particularly romantic with incredible morning views of Kanchenjunga, peaceful waterfalls, and quiet nature walks."
    },
    "solo_travel": {
        "keywords": ["solo", "backpacker", "hostelling", "alone"],
        "response": "Sikkim is one of the safest states in India for solo backpackers, including female travelers. There are excellent hostels in Gangtok, shared taxis are very common making cheap travel easy, and locals are immensely helpful."
    },
    "family_travel": {
        "keywords": ["family", "kids", "children", "elderly", "senior", "parents"],
        "response": "For family trips involving kids or elders, stick to Gangtok, Namchi, Ravangla, and Pelling as roads are better and medical help is accessible. Avoid extreme high altitudes like North Sikkim (Gurudongmar) for infants and people with heart/asthma conditions."
    },
    "safety_health": {
        "keywords": ["safety", "safe", "female", "altitude sickness", "ams", "medicine", "health", "hospital"],
        "response": "Sikkim is very safe with a low crime rate. However, Altitude Mountain Sickness (AMS) can occur at high locations like Tsomgo Lake or Gurudongmar. Keep yourself hydrated, don't rush, carry basic medications (like Diamox upon doctor's advice), and avoid alcohol in high altitudes."
    }
}

FALLBACK_RESPONSE = "I'm sorry, I couldn't understand your query. Could you please rephrase asking about specific Sikkim tourism topics like 'places to visit in East Sikkim', 'best time to travel', 'permits required', 'local food', or 'budget'?"
