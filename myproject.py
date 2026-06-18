import streamlit as st


st.set_page_config(
    page_title ="dynamic trip planner ",
    page_icon = "✈️",
    layout ="wide"

)

st.title('dynamic trip planners')

st.subheader('we are organizing a well packaged and well maintained trips for you')



login = st.text_input('enter your name to resgister ')
number = st.text_input('enetr your EMAIL id')





st.sidebar.header('trip settings')

select = st.sidebar.selectbox('with whom u are going to trip ',["Friends","Family","Solo"])
season = st.sidebar.radio('select which u are going to travel',["Winter ❄️","Summer ☀️","Monsoon 🌧️"])

trip_data = {
    "Friends": {
        "Monsoon 🌧️": {
            "destinations": [   
                {'name':"Coorg, Karnataka",'img':'https://images.pexels.com/photos/16524199/pexels-photo-16524199.jpeg'},
                {'name':"Munnar, Kerala",'img':'https://images.pexels.com/photos/14730465/pexels-photo-14730465.jpeg'},
                {'name':"Cherrapunji", 'img':'https://images.pexels.com/photos/18442775/pexels-photo-18442775.jpeg'}
               
     ],
            "activities":   ["Trekking in rain", "Waterfall hopping", "Bonfire nights", "River rafting"],
            "tips":         "Book a group cottage. Carry rain ponchos & extra clothes. Roads can get slippery!",
            "budget":       "₹5,000 – ₹10,000 per person",
            "emoji":        "🌧️🧑‍🤝‍🧑"
        },
        "Summer ☀️": {
            "destinations": [

                {'name':"Manali ",'img': 'https://images.pexels.com/photos/11538476/pexels-photo-11538476.jpeg'},
                { 'name':"Spiti Valley", 'img':'https://images.pexels.com/photos/28238899/pexels-photo-28238899.jpeg'},
                {'name':"Rishikesh, Uttarakhand",'img': 'https://images.pexels.com/photos/5107146/pexels-photo-5107146.jpeg'}
            ],
            "activities":   [
                            "Camping",''
                              "Bungee jumping", 
                              "Bike trips", 
                              "Cliff jumping"],
            "tips":         "Start road trips early morning. Carry sunscreen & sunglasses. Hydrate well!",
            "budget":       "₹6,000 – ₹12,000 per person",
            "emoji":        "☀️🧑‍🤝‍🧑"
        },
        "Winter ❄️": {
            "destinations": [
                {'name':'goa','img':'https://images.pexels.com/photos/978667/pexels-photo-978667.jpeg'},
                {  'name': "Jaisalmer ",'img':'https://images.pexels.com/photos/17374447/pexels-photo-17374447.jpeg'},
                {  'name': "Rajasthan", 'img': 'https://images.pexels.com/photos/29481959/pexels-photo-29481959.jpeg'}
                
    ],
            "activities":   ["Beach parties", "Desert camping", "Snow trekking", "New Year celebrations"],
            "tips":         "Book in advance — peak season! Carry heavy woollens for hills.",
            "budget":       "₹7,000 – ₹15,000 per person",
            "emoji":        "❄️🧑‍🤝‍🧑"
        },
    },
    "Family": {
        "Monsoon 🌧️": {
            "destinations": [
                
                { 'name':"Lonavala", 'img':'https://images.pexels.com/photos/18316702/pexels-photo-18316702.jpeg'},
                {'name':" Maharashtra",'img':'https://images.pexels.com/photos/35028369/pexels-photo-35028369.jpeg'}, 
                {'name':"Wayanad, Kerala",'img':'https://images.pexels.com/photos/30609923/pexels-photo-30609923.png'}
                 
    ],
            "activities":   ["Scenic viewpoints", "Nature walks", "Local food tours", "Resort stays"],
            "tips":         "Prefer resorts with indoor activities for kids. Avoid risky treks in heavy rain.",
            "budget":       "₹8,000 – ₹20,000 per family",
            "emoji":        "🌧️👨‍👩‍👧‍👦"
        },
        "Summer ☀️": {
            "destinations": [
                {"name": "Ooty, TN",               "img": "https://images.pexels.com/photos/37748486/pexels-photo-37748486.jpeg"},
                {"name": "Shimla, HP",             "img": "https://images.pexels.com/photos/1295878/pexels-photo-1295878.jpeg,w=656"},
                {"name": "Darjeeling, WB",         "img": "https://images.pexels.com/photos/33736751/pexels-photo-33736751.jpeg"},
            ],
            "activities": ["Toy train rides", "Tea garden walks", "Cable car rides", "Museum visits"],
            "tips":   "Hill stations are perfect in summer for families. Book hotels with good reviews for kids.",
            "budget": "₹10,000 – ₹25,000 per family",
            "emoji":  "☀️👨‍👩‍👧‍👦"
        },
        "Winter ❄️": {
            "destinations": [
                {"name": "Kerala Backwaters",      "img": "https://www.pexels.com/photo/wooden-house-above-the-water-14172615/"},
                {"name": "Agra + Jaipur",          "img": "https://www.pexels.com/photo/pavement-in-front-of-taj-mahal-in-agra-uttar-pradesh-india-18894126/"},
                {"name": "Andaman Islands",        "img": "https://www.pexels.com/photo/boats-in-a-bay-19160369/"},
            ],
            "activities": ["Houseboat stays", "Monument tours", "Beach relaxation", "Cultural shows"],
            "tips":   "Golden Triangle (Delhi-Agra-Jaipur) is great for all ages. Book houseboat early!",
            "budget": "₹15,000 – ₹35,000 per family",
            "emoji":  "❄️👨‍👩‍👧‍👦"
        },
    },
    "Solo": {
        "Monsoon 🌧️": {
            "destinations": [
                {"name": "Hampi, Karnataka",       "img": "https://www.pexels.com/photo/stone-chariot-in-vittala-temple-complex-18331785/"},
                {"name": "Shillong, Meghalaya",    "img": "https://www.pexels.com/photo/nohkalikai-falls-in-india-18442775/"},
                {"name": "Pondicherry",            "img": "https://www.pexels.com/photo/sunset-beach-scene-with-people-in-pondicherry-india-34264091/"},
            ],
            "activities": ["Solo cycling", "Cafe hopping", "Photography walks", "Journaling by waterfalls"],
            "tips":   "Stay in hostels — great to meet fellow travellers. Carry a power bank & offline maps.",
            "budget": "₹3,000 – ₹7,000 per person",
            "emoji":  "🌧️🧍"
        },
        "Summer ☀️": {
            "destinations": [
                {"name": "Ladakh, J&K",            "img": "https://www.pexels.com/photo/high-snowy-mounts-near-town-under-cloudy-sky-5202028/"},
                {"name": "Tawang, Arunachal",      "img": "https://www.pexels.com/photo/multi-color-buntings-across-a-road-8495440/"},
                {"name": "Chopta, Uttarakhand",    "img": "https://www.pexels.com/photo/breathtaking-trek-in-snowy-chopta-himalayas-30807615/"},
            ],
            "activities": ["Solo bike ride", "Monastery visits", "Star gazing", "High altitude treks"],
            "tips":   "Acclimatize properly in Ladakh. Inform someone of your itinerary. Carry first aid.",
            "budget": "₹8,000 – ₹18,000 per person",
            "emoji":  "☀️🧍"
        },
        "Winter ❄️": {
            "destinations": [
                {"name": "Gokarna, Karnataka",     "img": "https://www.pexels.com/photo/dramatic-rocky-coastal-landscape-with-ocean-waves-35067439/"},
                {"name": "Varkala, Kerala",        "img": "https://www.pexels.com/photo/scenic-coastal-view-with-palm-trees-and-beach-29914007/"},
                {"name": "Mcleod Ganj, HP",        "img": "https://www.pexels.com/photo/fog-over-green-valley-with-stream-19026391/"},
            ],
            "activities": ["Beach meditation", "Yoga retreats", "Himalayan village walks", "Book cafes"],
            "tips":   "Winter solo trips are peaceful & less crowded. Budget stays are easy to find.",
            "budget": "₹4,000 – ₹10,000 per person",
            "emoji":  "❄️🧍"
        },
    },
}
if login:
    st.markdown(f"## Hello, **{login}**! 👋 Here's your personalized trip plan:")

    plan = trip_data[select][season]


    st.info(f"{plan['emoji']}  **{select}** trip in **{season}**  |  💰 Budget: {plan['budget']}")


    st.markdown("### 📍 Top Destinations")

    cols = st.columns(3)   # one column per destination
    for i, dest in enumerate(plan["destinations"]):
        with cols[i]:
            # 📌 st.image with a URL — Streamlit fetches & displays it
            st.image(dest["img"], use_column_width=True)
            st.markdown(f"**{dest['name']}**")

    st.divider()


    # ── Activities & Tips side by side ───────────────────
    col_a, col_t = st.columns(2)

    with col_a:
        st.markdown("### 🎯 Activities")
        for activity in plan["activities"]:
            st.markdown(f"- {activity}")

    with col_t:
        st.markdown("### 💡 Pro Tips")
        st.info(plan["tips"])

    st.divider()

    if st.button("✅ Confirm My Trip Plan!", type="primary"):
        st.success(f"🎉 Trip confirmed for **{login}**! We'll send details to **{number}**. Have an amazing trip!")
        st.balloons()

else:
    st.warning("👆 Enter your name above to see your personalized trip plan!")











        















    










