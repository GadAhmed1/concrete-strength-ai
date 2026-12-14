# Concrete Strength Predictor

<br>
<br>

![Concrete Strength Predictor](./screenshotOfTool.JPG)

<br>
<br>

A simple machine learning web app that predicts the compressive strength of concrete (in MPa) based on its mix ingredients and age, before actually pouring or testing it in the lab.

## What is this project?

In real life, to know how strong a concrete mix is, civil engineers pour concrete cubes, wait 7 or 28 days for them to cure, and then crush them in a lab machine. That takes a lot of time and material.

The idea of this project is to use Machine Learning instead of waiting or using complicated manual formulas. We feed the model real data from 1,030 past lab tests, and it learns the relationship between the ingredients and the final strength. Once trained, you can just move some sliders in a web interface and get an instant prediction.

## How it works

The project is split into two main parts:

1. **Training the Model (`train_model.py`):**
   - Loads the dataset (`concrete_data.csv`) and cleans up extra spaces in the numbers and column names.
   - Splits the data into 80% for training (learning) and 20% for testing (checking accuracy).
   - Trains a **Random Forest Regressor** model. (In simple terms, Random Forest builds 100 small decision trees, each one guesses the strength based on different rules, and then it takes the average of all of them so the prediction is accurate and stable).
   - Saves the trained model into a file called `my_model.pkl` so we don't have to retrain it every time we open the app.

2. **The Web App (`app.py`):**
   - Built with **Streamlit**.
   - Gives you sliders in the sidebar to change the concrete mix amounts.
   - Sends your numbers to `my_model.pkl` and shows the predicted strength immediately (along with a quick note on whether the concrete is weak, normal, or high strength).
   - **Water Effect Chart:** It loops through different water amounts (from 120 to 250 kg/m3) while keeping all your other ingredients fixed, and plots a graph. This clearly shows a famous civil engineering rule: adding too much water makes the concrete much weaker (Water-to-Cement ratio).

## Dataset Columns Explained

The data comes from the well-known **UCI Concrete Compressive Strength Dataset** (1,030 concrete samples). Every row has 8 inputs and 1 output:

### Inputs (Ingredients & Time)
- **`cement` (kg/m3):** The main binder that holds everything together when mixed with water. More cement usually means stronger concrete.
- **`blast_furnace_slag` (kg/m3):** A recycled byproduct from making iron/steel. It is added to replace some of the cement, making the concrete more durable and stronger over long periods.
- **`fly_ash` (kg/m3):** A fine powder left over from burning coal in power plants. It helps make the fresh concrete easier to work with and adds strength later on.
- **`water` (kg/m3):** Needed to start the chemical reaction with cement (hydration). Too little water makes the mix hard to pour, while too much water leaves tiny holes after drying and weakens the concrete.
- **`superplasticizer` (kg/m3):** A chemical additive (admixture) that makes concrete very fluid and easy to pour **without** needing to add extra water.
- **`coarse_aggregate` (kg/m3):** Crushed stone or gravel. It makes up most of the concrete's volume and gives it body and strength.
- **`fine_aggregate` (kg/m3):** Sand. It fills the small empty spaces between the big stones so the mix is dense and solid.
- **`age` (days):** How many days the concrete was left to cure/harden (from 1 to 365 days). Concrete gets stronger as it ages (standard engineering tests are usually at 28 days).

### Output (What we are predicting)
- **`concrete_compressive_strength` (MPa):** The maximum pressure the concrete can handle before crushing, measured in Megapascals (MPa).

## Project Structure

```text
concrete-strength-ml/
│
├── data/
│   └── concrete_data.csv    # The dataset (1030 lab samples)
├── train_model.py           # Cleans data, trains Random Forest, saves my_model.pkl
├── app.py                   # Streamlit UI with sliders and water effect graph
├── my_model.pkl             # Saved trained model (generated after running train_model.py)
├── requirements.txt         # Python libraries needed to run the project
└── README.md                # Project explanation
```

## How to run it on your PC

1. Install the required libraries:
```bash
pip install -r requirements.txt
```

2. Train the model (this will print the accuracy and create `my_model.pkl`):
```bash
python train_model.py
```

3. Start the web app:
```bash
streamlit run app.py
```