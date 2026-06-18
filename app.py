import streamlit as st
from agent_graph import agent_graph

translations = {
    "ar": {
        "title": "المتجر الذكي",
        "agent_info": "معلومات الوكيل",
        "goal": "الهدف",
        "goal_text": "مساعدة الزبون في اختيار أفضل منتج حسب طلبه وميزانيته.",
        "role": "الدور",
        "role_text": "مساعد مبيعات ذكي.",
        "backstory": "الخلفية",
        "backstory_text": "خبير في منتجات الأدوات المنزلية.",
        "products": "المنتجات المتوفرة",
        "input": "اكتب طلب الزبون",
        "button": "اسأل المساعد",
        "result": "اقتراح المساعد",
        "best": "✅ المنتج المناسب لك",
        "price": "السعر",
        "category": "التصنيف",
        "reason": "سبب الاختيار",
        "reason_text": "لأن المنتج يطابق طلبك وضمن الميزانية المحددة.",
        "warning": "اكتب طلب أولاً",
        "not_found": "لم أجد المنتج المطلوب لذلك اخترت أقرب منتج مناسب.",
        "graph": "قرار LangGraph"
    },
    "en": {
        "title": "Smart Store Agent",
        "agent_info": "Agent Information",
        "goal": "Goal",
        "goal_text": "Help the customer choose the best product based on request and budget.",
        "role": "Role",
        "role_text": "Smart Sales Assistant",
        "backstory": "Backstory",
        "backstory_text": "Expert in home tools store products.",
        "products": "Available Products",
        "input": "Enter customer request",
        "button": "Ask Agent",
        "result": "Agent Suggestion",
        "best": "✅ Best Product For You",
        "price": "Price",
        "category": "Category",
        "reason": "Reason",
        "reason_text": "This product matches your request and budget.",
        "warning": "Please enter a request first",
        "not_found": "No exact match found, so I selected the closest product.",
        "graph": "LangGraph Decision"
    },
    "he": {
        "title": "סוכן חנות חכם",
        "agent_info": "מידע על הסוכן",
        "goal": "מטרה",
        "goal_text": "לעזור ללקוח לבחור את המוצר הטוב ביותר לפי בקשתו והתקציב.",
        "role": "תפקיד",
        "role_text": "סוכן מכירות חכם",
        "backstory": "רקע",
        "backstory_text": "מומחה למוצרי כלי בית.",
        "products": "מוצרים זמינים",
        "input": "כתוב את בקשת הלקוח",
        "button": "שאל את הסוכן",
        "result": "הצעת הסוכן",
        "best": "✅ המוצר המתאים עבורך",
        "price": "מחיר",
        "category": "קטגוריה",
        "reason": "סיבה",
        "reason_text": "המוצר מתאים לבקשה ולתקציב.",
        "warning": "כתוב בקשה קודם",
        "not_found": "לא נמצא מוצר מדויק ולכן נבחר המוצר הקרוב ביותר.",
        "graph": "החלטת LangGraph"
    }
}


def load_products():
    products = []

    with open("products.txt", "r", encoding="utf-8") as file:
        for line in file:
            en, ar, he, price, category = line.strip().split("|")
            products.append({
                "en": en,
                "ar": ar,
                "he": he,
                "price": int(price),
                "category": category
            })

    return products


def find_best_product(user_request, products, language):
    request = user_request.lower().strip()

    budget = 1000

    for word in request.split():
        if word.isdigit():
            budget = int(word)

    for product in products:
        product_name = product[language].lower().strip()

        if request == product_name:
            return product, True

    for product in products:
        product_name = product[language].lower().strip()

        if request in product_name or product_name in request:
            return product, True

    affordable = [p for p in products if p["price"] <= budget]

    if affordable:
        return affordable[0], False

    return min(products, key=lambda p: p["price"]), False


st.set_page_config(
    page_title="Smart Store Agent",
    page_icon="🛒",
    layout="centered"
)

language = st.selectbox("Language / اللغة / שפה", ["ar", "en", "he"])
t = translations[language]

st.title(t["title"])

with st.expander(t["agent_info"], expanded=True):
    st.write(f"**{t['goal']}**: {t['goal_text']}")
    st.write(f"**{t['role']}**: {t['role_text']}")
    st.write(f"**{t['backstory']}**: {t['backstory_text']}")

products = load_products()

st.subheader(t["products"])

for product in products:
    st.write(f"• {product[language]} - ₪ {product['price']}")

user_request = st.text_input(t["input"])

if st.button(t["button"]):

    if user_request:

        graph_result = agent_graph.invoke({
            "request": user_request,
            "decision": ""
        })

        product, exact_match = find_best_product(
            user_request,
            products,
            language
        )

        st.subheader(t["result"])

        st.success(
            f"""
{t['best']}

{product[language]}

{t['price']}: ₪ {product['price']}

{t['category']}: {product['category']}

{t['reason']}: {t['reason_text'] if exact_match else t['not_found']}

{t['graph']}: {graph_result['decision']}
"""
        )

    else:
        st.warning(t["warning"])س