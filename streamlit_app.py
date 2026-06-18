import math
import streamlit as st

st.set_page_config(
    page_title="분수 피자 놀이",
    page_icon="🍕",
    layout="centered",
)

st.title("🍕 분수로 배우는 피자 놀이")
st.write("초등학생이 분수를 입력하면 원형 피자 한 판에 색칠된 조각을 보여줘요.")


def make_pizza_svg(filled, total, topping_keys):
    size = 360
    radius = 150
    crust_radius = radius
    cheese_radius = radius - 18
    cx = cy = size / 2
    slice_angle = 360 / total
    parts = []

    parts.append(
        f"<circle cx='{cx}' cy='{cy}' r='{crust_radius}' fill='#d35400' stroke='#8b4513' stroke-width='12' />"
    )
    parts.append(
        f"<circle cx='{cx}' cy='{cy}' r='{cheese_radius}' fill='#f7dc6f' stroke='#d68910' stroke-width='3' />"
    )

    for i in range(total):
        start_angle = 90 - slice_angle * i
        end_angle = start_angle - slice_angle
        x1 = cx + cheese_radius * math.cos(math.radians(start_angle))
        y1 = cy - cheese_radius * math.sin(math.radians(start_angle))
        x2 = cx + cheese_radius * math.cos(math.radians(end_angle))
        y2 = cy - cheese_radius * math.sin(math.radians(end_angle))
        large_arc = 1 if slice_angle > 180 else 0
        fill_color = "#f1948a" if i < filled else "none"
        path = (
            f"<path d='M{cx},{cy} L{x1},{y1} A{cheese_radius},{cheese_radius} 0 {large_arc},0 {x2},{y2} Z' "
            f"fill='{fill_color}' stroke='#8b4513' stroke-width='1' opacity='0.85' />"
        )
        parts.append(path)
        parts.append(
            f"<line x1='{cx}' y1='{cy}' x2='{x1}' y2='{y1}' stroke='#8b4513' stroke-width='2' />"
        )

    topping_colors = {
        "페퍼로니": "#c0392b",
        "올리브": "#145a32",
        "치즈": "#f1c40f",
        "버섯": "#a1866f",
        "파인애플": "#f7dc6f",
    }
    topping_positions = []
    if topping_keys:
        step = 360 / max(len(topping_keys), 1)
        for idx, topping in enumerate(topping_keys):
            angle = 90 - idx * step
            for j in range(6):
                offset = 20 + 30 * (j % 3)
                theta = math.radians(angle - j * 60)
                tx = cx + offset * math.cos(theta)
                ty = cy - offset * math.sin(theta)
                topping_positions.append((tx, ty, topping_colors.get(topping, "#000000")))

    for tx, ty, color in topping_positions:
        parts.append(
            f"<circle cx='{tx}' cy='{ty}' r='10' fill='{color}' stroke='#8b4513' stroke-width='1' opacity='0.95' />"
        )

    parts.append(
        f"<circle cx='{cx}' cy='{cy}' r='18' fill='#d35400' stroke='#8b4513' stroke-width='4' />"
    )

    svg = (
        f"<svg width='{size}' height='{size}' viewBox='0 0 {size} {size}' "
        "xmlns='http://www.w3.org/2000/svg'>"
        + "".join(parts)
        + "</svg>"
    )
    return svg

st.markdown("---")

st.subheader("📥 분수 입력하기")
col1, col2 = st.columns(2)
with col1:
    numerator = st.number_input("분자", min_value=0, max_value=20, value=1, step=1)
with col2:
    denominator = st.number_input("분모", min_value=1, max_value=20, value=4, step=1)

pizza_toppings = {
    "페퍼로니": "🍅",
    "올리브": "🫒",
    "치즈": "🧀",
    "버섯": "🍄",
    "파인애플": "🍍",
}
selected_toppings = st.multiselect("토핑 선택하기", list(pizza_toppings.keys()), default=["치즈"])

if selected_toppings:
    topping_icons = " ".join(pizza_toppings[t] for t in selected_toppings)
    st.write(f"**선택된 토핑:** {topping_icons}")
else:
    st.write("**토핑을 선택해 보세요!**")

st.markdown("---")

if denominator == 0:
    st.error("분모는 0이 될 수 없어요. 1 이상의 숫자를 입력해 주세요.")
else:
    st.subheader("🎯 입력한 분수")
    st.write(f"**{numerator} / {denominator}**")

    if numerator < 0:
        st.warning("분자는 0 이상의 숫자여야 해요.")
    elif numerator > denominator:
        st.warning("분자가 분모보다 크면 부분 분수가 되어요. 전체 피자보다 더 많은 조각을 입력했어요.")
    else:
        filled = int(numerator)
        empty = int(denominator - numerator)
        st.write(f"전체 {denominator}조각 중 {filled}조각에 색이 입혀졌어요.")

        st.markdown("### 🍕 원형 피자 한 판")
        st.write("색깔이 입혀진 조각이 입력한 분수만큼이에요.")
        pizza_svg = make_pizza_svg(filled, denominator, selected_toppings)
        st.markdown(pizza_svg, unsafe_allow_html=True)

        if selected_toppings:
            st.markdown("**토핑으로 꾸며진 피자**")
            st.markdown(f"{topping_icons}  즐거운 피자 만들기!")

        if numerator == 0:
            st.info("아직 한 조각도 색이 입혀지지 않았어요. 분수가 0이에요.")
        elif numerator == denominator:
            st.success("정답! 전체 피자 한 판에 색깔이 모두 입혀졌어요.")
        else:
            st.write("원형 피자 한 판에 색을 입히면서 분수를 재미있게 배워보세요!")

st.markdown("---")
st.write("▶ 토핑을 골라서 피자를 꾸미고, 분수가 어떻게 변하는지 확인해 보세요!")
