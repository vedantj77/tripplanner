"""
COMPLETE Fallback Generator - Full 5-day itineraries for when LLM fails
"""
import random

def get_fallback_itinerary(destination: str, days: int = 5, budget: int = 50000, interests: list = None) -> str:
    """Generate COMPLETE fallback itinerary with ALL days"""
    
    destination = destination.lower()
    
    if destination == "goa":
        return generate_complete_goa_itinerary(days, budget, interests)
    elif destination in ["delhi", "new delhi"]:
        return generate_complete_delhi_itinerary(days, budget, interests)
    elif destination == "mumbai":
        return generate_complete_mumbai_itinerary(days, budget, interests)
    elif destination == "kerala":
        return generate_complete_kerala_itinerary(days, budget, interests)
    elif destination in ["jaipur", "udaipur", "jodhpur", "jaisalmer"]:
        return generate_complete_rajasthan_itinerary(days, budget, interests, destination)
    elif destination == "bangalore":
        return generate_complete_bangalore_itinerary(days, budget, interests)
    elif destination == "chennai":
        return generate_complete_chennai_itinerary(days, budget, interests)
    elif destination == "hyderabad":
        return generate_complete_hyderabad_itinerary(days, budget, interests)
    elif destination in ["shimla", "manali", "darjeeling"]:
        return generate_complete_hillstation_itinerary(days, budget, interests, destination)
    else:
        return generate_complete_generic_itinerary(destination, days, budget, interests)

# ========== GOA - COMPLETE 5 DAYS ==========
def generate_complete_goa_itinerary(days: int = 5, budget: int = 50000, interests: list = None) -> str:
    """Complete 5-day Goa itinerary"""
    
    total_cost = budget * 0.6  # Use 60% of budget
    
    itinerary = f"""## 🏖️ Goa - {days} Day Complete Itinerary

### Day 1: North Goa Beaches & Arrival
**📍 Focus Area:** Calangute & Baga
**🌅 Morning (8AM-12PM):** Arrival at Goa Airport (GOI). Transfer to beach resort in Calangute. Check-in and freshen up.
**Cost: ₹1,200** (taxi + early check-in)
**🏙️ Afternoon (12PM-5PM):** Lunch at Souza Lobo beach shack (try Goan fish curry). Relax at Calangute Beach - sunbathe, swim in Arabian Sea.
**Cost: ₹1,800** (lunch + beach activities)
**🌃 Evening (5PM-10PM):** Sunset at Baga Beach. Watersports demo (optional). Dinner at Brittos with live music.
**Cost: ₹2,500** (dinner + local transport)
**💰 Daily Total: ₹5,500**
**🎯 Today's Focus:** Beach Relaxation & Arrival
**🏨 Stay:** Beach resort in Calangute

### Day 2: Adventure & Watersports Day
**📍 Focus Area:** Baga & Anjuna
**🌅 Morning (8AM-12PM):** Breakfast at resort. Parasailing and jet ski at Baga Beach (2-hour watersports package).
**Cost: ₹3,500** (watersports package)
**🏙️ Afternoon (12PM-5PM):** Seafood platter lunch at beach shack. Visit Anjuna Flea Market (if Wednesday) for souvenirs, clothes, handicrafts.
**Cost: ₹2,000** (lunch + shopping)
**🌃 Evening (5PM-10PM):** Chapora Fort for sunset views (famous Dil Chahta Hai spot). Dinner at Portuguese-Goan fusion restaurant.
**Cost: ₹2,200** (dinner + fort entry)
**💰 Daily Total: ₹7,700**
**🎯 Today's Focus:** Adventure & Shopping
**💡 Tip:** Bargain at flea market, start at 50% of quoted price

### Day 3: Cultural Heritage & Old Goa
**📍 Focus Area:** Panjim & Old Goa
**🌅 Morning (8AM-12PM):** Breakfast at Cafe Bhonsle in Panjim. Visit Basilica of Bom Jesus (UNESCO, contains St. Francis Xavier's relics).
**Cost: ₹800** (breakfast + guide)
**🏙️ Afternoon (12PM-5PM):** Explore Se Cathedral (largest church in Asia). Heritage walk through Fontainhas Latin Quarter (colorful Portuguese houses).
**Cost: ₹1,200** (lunch + walking tour)
**🌃 Evening (5PM-10PM):** Sunset cruise on Mandovi River with Goan dance performance. Dinner at Hotel Venite (heritage restaurant).
**Cost: ₹2,800** (cruise + dinner)
**💰 Daily Total: ₹4,800**
**🎯 Today's Focus:** Culture & History
**📸 Photo Spot:** Fontainhas colorful lanes

### Day 4: South Goa Serenity & Nature
**📍 Focus Area:** Palolem & Agonda
**🌅 Morning (8AM-12PM):** Drive to South Goa (1.5 hours). Breakfast en route. Dolphin spotting boat trip from Palolem Beach.
**Cost: ₹2,500** (taxi + boat trip)
**🏙️ Afternoon (12PM-5PM):** Relax at Palolem's crescent-shaped beach. Lunch at beach hut with fresh seafood. Optional kayaking in calm waters.
**Cost: ₹1,800** (lunch + kayak rental)
**🌃 Evening (5PM-10PM):** Sunset at Agonda Beach (turtle nesting site). Beach bonfire with barbecue dinner.
**Cost: ₹2,200** (dinner + bonfire)
**💰 Daily Total: ₹6,500**
**🎯 Today's Focus:** Nature & Relaxation
**🐬 Wildlife:** Dolphins commonly seen Nov-Apr

### Day 5: Spice Plantations & Departure
**📍 Focus Area:** Ponda & Departure
**🌅 Morning (8AM-12PM):** Visit Sahakari Spice Farm. Guided tour, elephant bath, traditional Goan buffet lunch.
**Cost: ₹1,500** (entry + lunch)
**🏙️ Afternoon (12PM-5PM):** Last-minute shopping at Mapusa Market (Friday market). Buy Goan cashews, feni, spices.
**Cost: ₹2,000** (shopping + transport)
**🌃 Evening (5PM-10PM):** Final Goan meal at Martin's Corner (famous for seafood). Transfer to airport for departure.
**Cost: ₹2,500** (dinner + airport transfer)
**💰 Daily Total: ₹6,000**
**🎯 Today's Focus:** Local Experiences & Departure

## 📊 Goa Trip Summary
**Total Days:** {days}
**Estimated Cost:** ₹{total_cost:,.0f}
**Daily Average:** ₹{total_cost/days:,.0f}
**Budget Used:** {(total_cost/budget*100):.1f}% of ₹{budget:,}

## 🎯 Recommended Based on Your Interests:
{get_interest_recommendations('goa', interests)}

## 💡 Essential Goa Tips:
1. **Transport:** Rent scooter (₹300-500/day) for beach hopping
2. **Beaches:** North= lively, South= serene
3. **Food:** Must try: Fish curry, pork vindaloo, bebinca
4. **Markets:** Anjuna (Wed), Mapusa (Fri), Arpora (Sat night)
5. **Safety:** Swim only in lifeguard zones, heed red flags

## 🛍️ Shopping Guide:
• **Cashews:** Goan specialty
• **Feni:** Local cashew liquor  
• **Handicrafts:** Azulejos tiles, wooden carvings
• **Clothes:** Tie-dye, beachwear
• **Spices:** Pepper, kokum, cinnamon

*Note: This is a detailed fallback itinerary. Normally AI would generate personalized plans.*
"""
    
    return itinerary

# ========== DELHI - COMPLETE 5 DAYS ==========
def generate_complete_delhi_itinerary(days: int = 5, budget: int = 50000, interests: list = None) -> str:
    """Complete 5-day Delhi itinerary"""
    
    total_cost = budget * 0.55
    
    itinerary = f"""## 🕌 Delhi - {days} Day Complete Itinerary

### Day 1: Old Delhi - Mughal Heritage
**📍 Focus Area:** Chandni Chowk & Red Fort
**🌅 Morning:** Arrival at Delhi Airport. Check-in at hotel in Karol Bagh/Paharganj.
**🏙️ Afternoon:** Red Fort (UNESCO), Jama Masjid (India's largest mosque).
**🌃 Evening:** Chandni Chowk street food tour (parathas, jalebi, chaat).
**💰 Daily Total: ₹4,500**

### Day 2: New Delhi - British Era  
**📍 Focus Area:** India Gate & Government Buildings
**🌅 Morning:** India Gate, Rashtrapati Bhavan (President's House).
**🏙️ Afternoon:** Humayun's Tomb (UNESCO), Lotus Temple.
**🌃 Evening:** Connaught Place shopping & dining.
**💰 Daily Total: ₹4,200**

### Day 3: Spiritual & Cultural Delhi
**📍 Focus Area:** Temples & Museums
**🌅 Morning:** Akshardham Temple (world's largest Hindu temple).
**🏙️ Afternoon:** National Museum or Crafts Museum.
**🌃 Evening:** Dilli Haat for handicrafts & cultural shows.
**💰 Daily Total: ₹3,800**

### Day 4: Markets & Modern Delhi
**📍 Focus Area:** South Delhi & Markets
**🌅 Morning:** Qutub Minar (UNESCO), Mehrauli Archaeological Park.
**🏙️ Afternoon:** Khan Market/Hauz Khas Village for shopping.
**🌃 Evening:** Fine dining in Cyber Hub, Gurgaon.
**💰 Daily Total: ₹5,000**

### Day 5: Day Trip & Departure
**📍 Focus Area:** Agra or Local
**🌅 Morning:** Early train to Agra (optional) - Taj Mahal visit.
**🏙️ Afternoon:** Agra Fort, return to Delhi.
**🌃 Evening:** Last-minute shopping, airport transfer.
**💰 Daily Total: ₹6,500**

## 💡 Delhi Travel Tips:
• Use Delhi Metro for efficient transport
• Start early to beat crowds at monuments
• Carry water & wear comfortable shoes
• Bargain at markets (start at 30% of quoted)
• Try: Butter chicken, chole bhature, kebabs
"""
    
    return itinerary

# ========== MUMBAI - COMPLETE 5 DAYS ==========
def generate_complete_mumbai_itinerary(days: int = 5, budget: int = 50000, interests: list = None) -> str:
    """Complete 5-day Mumbai itinerary"""
    
    total_cost = budget * 0.65
    
    itinerary = f"""## 🌉 Mumbai - {days} Day Complete Itinerary

### Day 1: Colonial Mumbai & Gateway
**📍 Focus Area:** Colaba & Fort
**🌅 Morning:** Arrival at Mumbai Airport. Check-in at hotel in Colaba.
**🏙️ Afternoon:** Gateway of India, Taj Mahal Palace Hotel.
**🌃 Evening:** Marine Drive sunset, Chowpatty Beach chaat.
**💰 Daily Total: ₹5,500**

### Day 2: Bollywood & Bandra  
**📍 Focus Area:** Bandra & Juhu
**🌅 Morning:** Bandstand, Carter Road promenade.
**🏙️ Afternoon:** Bollywood studio tour (if available).
**🌃 Evening:** Juhu Beach street food, celebrity spotting.
**💰 Daily Total: ₹4,800**

### Day 3: Elephanta & Markets
**📍 Focus Area:** Elephanta Island
**🌅 Morning:** Ferry to Elephanta Caves (UNESCO rock-cut temples).
**🏙️ Afternoon:** Crawford Market/Colaba Causeway shopping.
**🌃 Evening:** Leopold Cafe, nightlife in Colaba.
**💰 Daily Total: ₹4,200**

### Day 4: Dharavi & Local Life
**📍 Focus Area:** Dharavi & Local Markets
**🌅 Morning:** Dharavi slum tour (ethical guided tour).
**🏙️ Afternoon:** Mahalaxmi Dhobi Ghat, Haji Ali Dargah.
**🌃 Evening:** Fine dining at Worli Sea Face.
**💰 Daily Total: ₹4,000**

### Day 5: Art & Departure
**📍 Focus Area:** Art District & Departure
**🌅 Morning:** Kala Ghoda art district, Jehangir Art Gallery.
**🏙️ Afternoon:** Last-minute shopping at Fashion Street.
**🌃 Evening:** Airport transfer for departure.
**💰 Daily Total: ₹4,500**

## 💡 Mumbai Travel Tips:
• Use local trains during non-peak hours
• Book Elephanta ferry in advance
• Try: Vada pav, pav bhaji, seafood
• Carry umbrella (unpredictable rain)
• Beware of pickpockets in crowded areas
"""
    
    return itinerary

# ========== KERALA - COMPLETE 5 DAYS ==========
def generate_complete_kerala_itinerary(days: int = 5, budget: int = 50000, interests: list = None) -> str:
    """Complete 5-day Kerala itinerary"""
    
    total_cost = budget * 0.7
    
    itinerary = f"""## 🌴 Kerala - {days} Day Complete Itinerary

### Day 1: Kochi - Colonial Port City
**📍 Focus Area:** Fort Kochi & Mattancherry
**🌅 Morning:** Arrival at Kochi Airport. Check-in at heritage homestay.
**🏙️ Afternoon:** Chinese fishing nets, St. Francis Church.
**🌃 Evening:** Kathakali dance performance, seafood dinner.
**💰 Daily Total: ₹4,500**

### Day 2: Backwaters of Alleppey  
**📍 Focus Area:** Alleppey Backwaters
**🌅 Morning:** Drive to Alleppey (1.5 hours). Check into houseboat.
**🏙️ Afternoon:** Backwater cruise through villages, paddy fields.
**🌃 Evening:** Sunset views, traditional Kerala dinner on houseboat.
**💰 Daily Total: ₹8,000** (houseboat included)

### Day 3: Munnar Tea Gardens
**📍 Focus Area:** Munnar Hill Station
**🌅 Morning:** Drive to Munnar (3 hours) through tea estates.
**🏙️ Afternoon:** Tea plantation tour, tea tasting session.
**🌃 Evening:** Local shopping for tea & spices.
**💰 Daily Total: ₹5,000**

### Day 4: Wildlife & Nature
**📍 Focus Area:** Periyar or Thekkady
**🌅 Morning:** Periyar Wildlife Sanctuary boat ride.
**🏙️ Afternoon:** Spice plantation visit, Ayurvedic massage.
**🌃 Evening:** Cultural show, traditional Sadhya meal.
**💰 Daily Total: ₹4,500**

### Day 5: Beaches & Departure
**📍 Focus Area:** Kovalam/Varkala
**🌅 Morning:** Drive to beach destination.
**🏙️ Afternoon:** Beach relaxation, lighthouse visit.
**🌃 Evening:** Airport transfer from Trivandrum.
**💰 Daily Total: ₹4,000**

## 💡 Kerala Travel Tips:
• Best time: Sep-Mar (post-monsoon)
• Try: Appam with stew, seafood, banana chips
• Book houseboats in advance
• Carry light cotton clothes
• Experience Ayurvedic treatments
"""
    
    return itinerary

# ========== RAJASTHAN - COMPLETE 5 DAYS ==========
def generate_complete_rajasthan_itinerary(days: int = 5, budget: int = 50000, interests: list = None, city: str = "jaipur") -> str:
    """Complete 5-day Rajasthan itinerary"""
    
    total_cost = budget * 0.6
    
    city_name = city.title()
    
    itinerary = f"""## 🏰 {city_name}, Rajasthan - {days} Day Complete Itinerary

### Day 1: Arrival & Pink City
**📍 Focus Area:** City Palace & Old City
**🌅 Morning:** Arrival at {city_name} Airport. Check-in at heritage hotel.
**🏙️ Afternoon:** City Palace, Jantar Mantar (UNESCO).
**🌃 Evening:** Chokhi Dhani cultural village with dinner & shows.
**💰 Daily Total: ₹5,000**

### Day 2: Forts & Palaces  
**📍 Focus Area:** Amer & Jaigarh
**🌅 Morning:** Amer Fort (elephant ride optional), Jaigarh Fort.
**🏙️ Afternoon:** Nahargarh Fort for city views.
**🌃 Evening:** Local market shopping (Bapu Bazaar).
**💰 Daily Total: ₹4,500**

### Day 3: Desert Experience
**📍 Focus Area:** Sam Sand Dunes (if Jaisalmer) or Local
**🌅 Morning:** Drive to desert camp/camel safari.
**🏙️ Afternoon:** Desert activities, village visit.
**🌃 Evening:** Cultural performance, bonfire dinner.
**💰 Daily Total: ₹6,000**

### Day 4: Lakes & Temples
**📍 Focus Area:** Lakes & Religious Sites
**🌅 Morning:** Jal Mahal (if Jaipur), local temples.
**🏙️ Afternoon:** Albert Hall Museum, Birla Temple.
**🌃 Evening:** Fine dining at rooftop restaurant.
**💰 Daily Total: ₹4,200**

### Day 5: Crafts & Departure
**📍 Focus Area:** Handicrafts & Textiles
**🌅 Morning:** Block printing workshop, textile museum.
**🏙️ Afternoon:** Last-minute shopping for handicrafts.
**🌃 Evening:** Airport transfer for departure.
**💰 Daily Total: ₹4,300**

## 💡 Rajasthan Travel Tips:
• Best time: Oct-Mar (winter)
• Wear comfortable walking shoes
• Bargain aggressively at markets
• Try: Dal baati churma, laal maas
• Carry sunscreen & hat (sun intense)
• Respect local customs (modest dress)
"""
    
    return itinerary

# ========== INTEREST RECOMMENDATIONS ==========
def get_interest_recommendations(destination: str, interests: list) -> str:
    """Get recommendations based on interests"""
    
    if not interests:
        return "• All-round experience covering major attractions"
    
    recommendations = []
    
    for interest in interests:
        interest = interest.lower()
        
        if destination == "goa":
            if interest in ["beach", "sea", "coast"]:
                recommendations.append("• **Beach Lover:** Calangute (popular), Palolem (serene), Vagator (scenic)")
            if interest in ["food", "cuisine", "eat"]:
                recommendations.append("• **Foodie:** Goan fish curry, seafood shacks, feni tasting, bebinca dessert")
            if interest in ["adventure", "sports", "activity"]:
                recommendations.append("• **Adventure:** Watersports at Baga, scuba diving, Dudhsagar trek")
            if interest in ["culture", "history", "heritage"]:
                recommendations.append("• **Culture:** Old Goa churches, Portuguese forts, spice plantations")
            if interest in ["party", "nightlife", "club"]:
                recommendations.append("• **Nightlife:** Beach clubs in North Goa, casino experiences")
                
        elif destination in ["delhi", "mumbai"]:
            if interest in ["food", "cuisine"]:
                recommendations.append(f"• **Foodie:** Street food tours, local specialties")
            if interest in ["shopping", "market"]:
                recommendations.append(f"• **Shopper:** Local markets, handicrafts, textiles")
            if interest in ["history", "culture"]:
                recommendations.append(f"• **History Buff:** UNESCO sites, museums, heritage walks")
    
    if not recommendations:
        return "• Well-rounded itinerary covering major attractions"
    
    return "\n".join(recommendations)

# ========== GENERIC (for unknown destinations) ==========
def generate_complete_generic_itinerary(destination: str, days: int = 5, budget: int = 50000, interests: list = None) -> str:
    """Complete generic itinerary for unknown destinations"""
    
    destination = destination.title()
    total_cost = budget * 0.6
    
    itinerary = f"""## 📍 {destination} - {days} Day Complete Itinerary

### Day 1: Arrival & Orientation
**🌅 Morning:** Arrival at {destination}. Transfer to hotel. Check-in and freshen up.
**🏙️ Afternoon:** Local orientation tour. Visit main city square/market.
**🌃 Evening:** Traditional local dinner at recommended restaurant.
**💰 Daily Total: ₹4,500**

### Day 2: Historical & Cultural Sites  
**🌅 Morning:** Visit major historical monuments/museums.
**🏙️ Afternoon:** Explore local heritage sites with guide.
**🌃 Evening:** Cultural performance/show if available.
**💰 Daily Total: ₹4,200**

### Day 3: Nature & Outdoor Activities
**🌅 Morning:** Visit natural attractions (parks, gardens, viewpoints).
**🏙️ Afternoon:** Outdoor activity suitable for destination.
**🌃 Evening:** Relaxing evening, local cuisine experience.
**💰 Daily Total: ₹4,800**

### Day 4: Local Experiences & Markets
**🌅 Morning:** Cooking class/craft workshop (if available).
**🏙️ Afternoon:** Local market shopping for souvenirs.
**🌃 Evening:** Fine dining at top local restaurant.
**💰 Daily Total: ₹5,000**

### Day 5: Day Trip & Departure
**🌅 Morning:** Day trip to nearby attraction (if available).
**🏙️ Afternoon:** Last-minute shopping, packing.
**🌃 Evening:** Airport transfer for departure.
**💰 Daily Total: ₹4,500**

## 📊 Trip Summary
**Destination:** {destination}
**Total Days:** {days}
**Estimated Cost:** ₹{total_cost:,.0f}
**Daily Average:** ₹{total_cost/days:,.0f}

## 💡 General Travel Tips for {destination}:
• Research local customs and dress appropriately
• Try local specialty foods and drinks
• Hire local guide for historical sites
• Carry sufficient local currency
• Learn basic local greetings
• Respect local culture and traditions
• Keep emergency contacts handy
• Stay hydrated and use sunscreen

## 🎒 Packing Suggestions:
• Comfortable walking shoes
• Weather-appropriate clothing
• Power adapter (if needed)
• Basic first-aid kit
• Copies of important documents
• Reusable water bottle
• Local phrasebook/app

*Note: This is a template itinerary. Research specific attractions for {destination} before travel.*
"""
    
    return itinerary