# Identifying Elevated Seclusion Risk in Schools Through Machine Learning

**AI Studio Challenge Project: AI-Driven Resource Allocation to Reduce Restrictive Practices**
Break Through Tech AI Studio · Host company: Capital One · Fall 2026

---

### 👥 **Team Members**

| Name | GitHub Handle | Contribution |
|------|---------------|--------------|
| Arwah Ajmeri | @arwahajmeri | Restraint and seclusion data cleaning, XGBoost modeling, final presentation (project overview, goals, approach) |
| Sophia Siraj | @SStar2 | Suspension and expulsion data preparation, XGBoost modeling, final presentation (final thoughts and takeaways) |
| Joanna Gutierrez | @isabellawtu09
 | School support and referrals/arrests data preparation, XGBoost modeling, final presentation (data and modeling slides) |
| Hanna Gibrel-Ali | @hgibrel34
 | Harassment/bullying and offenses data preparation, XGBoost modeling |
| Mahkei Romero | @MRome24 | COVID indicator and justice facility data preparation, Random Forest modeling, final presentation |
| Bernardo Xie | @annberjin | Enrollment and transfers data preparation, Random Forest modeling |
| Kaylin Platt | @kop6-spec | Random Forest modeling, final presentation (introduction and overview) |

**Challenge Advisor:** Caroline Tentor · **AI Studio Coach:** Shaun Figueiro

---

## 🎯 **Project Highlights**

- Built and compared two decision-tree models, **XGBoost** and **Random Forest**, to flag high schools at elevated risk of student seclusion using federal Civil Rights Data Collection (CRDC) data.
- Used a time-based split (train on 2017-18, 2020-21, 2021-22; test on 2023-24) so the models are evaluated on a year they never saw.
- Random Forest caught the most at-risk schools (**64.5% recall**); XGBoost was the most precise when it flagged a school (**56.2% precision**). A "never flag anyone" baseline scores 91.2% accuracy with 0% recall, which is why we judge models on recall and precision, not accuracy.
- Surfaced the factors most associated with elevated seclusion, led by special education (IDEA) enrollment rates and rates of physical attacks without a weapon, to help administrators see where additional support may be needed.
- Built a Streamlit dashboard prototype so non-technical administrators can explore risk and contributing factors.
- All findings describe **associations, not causes**.

---

## 👩🏽‍💻 **Setup and Installation**

```bash
# 1. Clone the repository
git clone https://github.com/Break-Through-Tech/Capital-One-1B-ai-driven-resource-allocation-to-reduce-restrictive-practices.git
cd Capital-One-1B-ai-driven-resource-allocation-to-reduce-restrictive-practices

# 2. (Optional) create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install pandas numpy scikit-learn xgboost streamlit matplotlib seaborn
```

**Data:** Download the CRDC files for 2017-18, 2020-21, 2021-22, and 2023-24 from the [U.S. Department of Education CRDC page](https://www.ed.gov/laws-and-policy/civil-rights-laws/civil-rights-data-collection-crdc/civil-rights-data) and keep the CRDC data-element documentation open while you work, since variable names and codes change between years. [TODO: add where the cleaned/merged dataset lives (Drive link or repo folder) and the file path the notebooks expect.]

**Run:**
1. Run the data cleaning notebooks/scripts, then the merge step, to produce the single combined dataset.
2. Run the XGBoost and Random Forest modeling notebooks (Google Colab or Jupyter).
3. Launch the dashboard: `streamlit run [TODO: dashboard file name].py`

---

## 🏗️ **Project Overview**

This project was completed as part of the **Break Through Tech AI Studio**, with **Capital One** as the host company. Schools sometimes use restrictive practices such as restraint and seclusion, and administrators and districts need better insight into which schools may need additional support and resources.

**Objective:** Identify high schools with elevated seclusion risk and determine which school characteristics are most associated with that outcome.

**Why it matters:**
1. Lets districts be proactive and step in before a behavioral crisis.
2. Helps direct limited funding to the schools that need it most.
3. Can surface schools that report few or no incidents but look similar to high-seclusion schools. These *may* be underreporting, and are worth a closer look.

**Scope note:** The tool supports data-informed decisions. It does **not** claim to know which interventions will reduce seclusion.

---

## 📊 **Data Exploration**

**Source:** [Civil Rights Data Collection (CRDC)](https://www.ed.gov/laws-and-policy/civil-rights-laws/civil-rights-data-collection-crdc/civil-rights-data), a federal survey of U.S. public schools, at district and school level.

**Years used:** 2017-18, 2020-21, 2021-22, 2023-24. The 2015-16 collection was set aside because of its complexity, with advisor approval.

**Format and size:** Tabular files. The combined dataset covers **2,677 schools across four collection years** with **589 columns**.

**Feature categories:** restraint and seclusion, enrollment, suspensions, expulsions, justice facilities, referrals and arrests, offenses, harassment and bullying, school support, COVID indicators.

**Target:** Restraint and seclusion events per school year, converted to a per-student rate. Following advisor guidance, elevated risk is based on seclusion relative to enrollment, with the highest-rate schools treated as at risk.

**What we found in EDA**
- About **85% of school-years report zero** restraint and seclusion events. The average is about 3 events, and the maximum is 1,258.
- Extreme values are mostly special education programs, alternative schools, and justice facilities.

**Cleaning and feature engineering**
- Replaced missing-value and negative reserve codes with `NaN`. A missing value is not a zero.
- Kept schools that appear in all four collection years, matched using `COMBOKEY` (district + school ID).
- Filtered to **high school level** data only.
- Converted raw counts to **per-student rates** so schools of different sizes can be compared fairly.
- Flagged non-traditional schools (justice facilities, alternative schools, special education programs).
- Removed predictors with no observed values in the training set.

**Challenges and assumptions**
- The data includes COVID-affected years, and schools differ in how completely they report.
- Blank restraint counts can mean "zero" or "not reported." In one test, leaving them blank dropped XGBoost's ROC-AUC to 0.63 until they were recoded to 0.

---

## 🧠 **Model Development**

| Model | Task | Notes |
|-------|------|-------|
| **Baseline** | Always predicts "no seclusion" | Shows how imbalanced the data is |
| **XGBoost** | Classifies risk level (low, moderate, high, very high) | Trees built step by step, each correcting the last; handles blanks natively; `scale_pos_weight` for rare outcomes; more tuning required |
| **Random Forest** | Binary: elevated seclusion risk (1) vs. not (0) | 100 decision trees voting together; resists overfitting; blank and categorical values must be handled before training |

**Training setup:** Time-based split. Train on 2017-18, 2020-21, and 2021-22. Test on 2023-24. This follows our advisor's suggestion to train on earlier years and test on the most recent.

**Evaluation:** Recall and precision on the elevated-risk class, since only a small share of schools report seclusion and accuracy alone is misleading.

---

## 📈 **Results & Key Findings**

| Model | Recall | Precision | Accuracy |
|-------|--------|-----------|----------|
| Baseline (always "no seclusion") | 0% | n/a | 91.2% |
| XGBoost | 49.3% | 56.2% | not reported |
| Random Forest | 64.5% | 23.6% | not reported |

**Reading the tradeoff:** Random Forest finds more at-risk schools but also flags many that are not. XGBoost flags fewer schools but is right more often. Which is better depends on whether missing a risky school or flagging a safe one costs more.

**Top factors associated with elevated seclusion risk (Random Forest, Gini importance)**
- Special education (IDEA) enrollment and enrollment rates ranked among the top predictors.
- Higher rates of physical attacks without a weapon were also strongly associated with elevated seclusion.

These point to areas where additional support, such as special education resources and behavioral specialists, may be worth examining. They are associations in observational data, not proof of cause.

---

## 🚀 **Next Steps**

**Limitations**
- Associations only. The model cannot say what causes seclusion or which intervention would reduce it.
- Under-reporting and inconsistent reporting affect both the labels and the features.
- Testing on a single year (2023-24) limits how confident we can be in performance over time.
- Random Forest precision is low (23.6%), so many flagged schools are false alarms. Flags should prompt a closer look, not a conclusion.
- Data from 2020-22 reflects COVID disruption.

**With more time**
- Finalize the Streamlit dashboard for stakeholder use.
- Complete a trustworthiness and fairness check across school and student groups.
- Add SHAP explanations for individual school predictions.
- Explore district-level and school-level views, additional years, and an intervention-suggestion tool.

---

## 📝 **License**

[TODO: confirm with Challenge Advisor.] Proposed: MIT License.

---

## 📄 **References**

- U.S. Department of Education, Office for Civil Rights. [Civil Rights Data Collection (CRDC)](https://www.ed.gov/laws-and-policy/civil-rights-laws/civil-rights-data-collection-crdc/civil-rights-data) and CRDC data-element documentation.
- XGBoost and scikit-learn (Random Forest) documentation.

---

## 🙏 **Acknowledgements**

Thank you to our Challenge Advisor, Caroline Tentor, our AI Studio Coach, Shaun Figueiro, Capital One, and Break Through Tech for their guidance and support.
