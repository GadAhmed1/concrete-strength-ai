import streamlit as st
import joblib
import matplotlib.pyplot as plt


st.title("Concrete Strength Predictor")
st.write("Move the sliders on the left to test your concrete mix and see the strength.")

model = joblib.load("my_model.pkl")


st.sidebar.header("Mix Ingredients (kg/m3)")

cem=st.sidebar.slider("Cement", 100.0, 550.0, 320.0)
slag = st.sidebar.slider("Blast Furnace Slag", 0.0, 360.0, 0.0)
ash = st.sidebar.slider("Fly Ash", 0.0, 200.0, 0.0)
wat=st.sidebar.slider("Water", 120.0, 250.0, 180.0)
sp = st.sidebar.slider("Superplasticizer", 0.0, 35.0, 2.5)
coarse = st.sidebar.slider("Coarse Aggregate", 800.0, 1150.0, 1000.0)
fine=st.sidebar.slider("Fine Aggregate", 550.0, 1000.0, 700.0)
age = st.sidebar.slider("Age (Days)", 1, 365, 28)


# predict for current mix
user_inp = [[cem, slag, ash, wat, sp, coarse, fine, age]]
res = model.predict(user_inp)[0]


st.subheader(f"Predicted Strength: {round(res, 2)} MPa")

if res < 20:
    st.warning("Weak concrete strength")
elif res < 40:
    st.info("Normal structural concrete strength")
else:
    st.success("High strength concrete!")



# plot water
st.write("---")
st.write("### How Water Affects Strength")

w_list = []
p_list = []

for w in range(120, 255, 10):
    w_list.append(w)
    temp = [[cem, slag, ash, w, sp, coarse, fine, age]]
    p_list.append(model.predict(temp)[0])


fig, ax = plt.subplots()
ax.plot(w_list, p_list)
ax.scatter([wat], [res], color="red", label="Your mix")
ax.set_xlabel("Water (kg/m3)")
ax.set_ylabel("Compressive Strength (MPa)")
ax.set_title("Effect of adding more water (keeping everything else fixed)")
ax.legend()

st.pyplot(fig)