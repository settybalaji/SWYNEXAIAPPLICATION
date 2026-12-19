# 🛡️ Spam Message Detector — Final AI Application

A beginner-friendly machine learning app that reads a text message and predicts whether it is **spam** or **not spam**. It includes a training script and an interactive web demo.

**GitHub repository:** `https://github.com/settybalaji/ai-spam-detector` *(replace with your actual repo URL after pushing)*

---

## 1. Problem

Scam and spam messages (fake prizes, fake bank alerts, fake job offers) reach people every day and can lead to financial loss. The goal is a small, easy-to-understand AI tool that flags suspicious messages so a person can pause before clicking or replying.

**Task type:** binary text classification (`spam` vs `ham`, where ham means a normal message).

## 2. Method

| Step | What we do | Tool |
|------|-----------|------|
| 1. Data | Short labeled messages in `data/messages.csv` (47 samples: spam and normal) | pandas |
| 2. Text to numbers | **TF-IDF** turns each message into word and word-pair weights; common words are removed | scikit-learn |
| 3. Model | **Logistic Regression** learns which words push a message toward spam | scikit-learn |
| 4. Evaluate | 75/25 train/test split, precision, recall, confusion matrix | scikit-learn |
| 5. Demo | Streamlit page loads the saved model and shows a spam probability | Streamlit |

**Why this approach?** TF-IDF + Logistic Regression is fast, needs no GPU, and is easy to explain, which is ideal for learning.

### Result on the included sample data
- Test accuracy about **83%** on 12 held-out messages (all normal messages were correct; some spam was missed).
- This test set is very small, so treat the number as a demo, not a guarantee.

## 3. Demo

### Run it yourself
```bash
# 1. (optional) create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. install dependencies
pip install -r requirements.txt

# 3. train the model (creates model/spam_model.joblib)
python train.py

# 4. start the web app
streamlit run app.py
```
Open the link shown in the terminal (usually http://localhost:8501), paste a message, and click **Check message**.

### Try these
- `Congratulations! You won a free gift card. Click the link to claim now` → likely spam
- `Can you send me the notes from today's class?` → likely not spam

*(Add a screenshot here: `docs/screenshot.png`)*

## 4. Project structure
```
ai-spam-detector/
├── app.py              # Streamlit demo
├── train.py            # trains and saves the model
├── data/messages.csv   # small labeled dataset
├── model/              # saved model appears here
├── requirements.txt
└── README.md
```

## 5. Limitations
- **Tiny dataset:** 47 messages cannot cover real-world scams. For better results, retrain on a larger public dataset such as the SMS Spam Collection (put it in the same `label,text` CSV format).
- **Word-based only:** the model ignores sender, links, images, and context, and misses new scam wording it has never seen.
- **English-focused:** messages in other languages or mixed languages (for example Hinglish or Kannada in English letters) will perform poorly.
- **False positives and negatives:** real messages may be flagged, and real spam may slip through.
- **Not a security product:** use it for learning and as a second opinion only.

## 6. Ethics and responsible use
- **Privacy:** never paste private or sensitive messages (OTPs, passwords, bank details) into any tool you do not control. This app runs locally and stores nothing, but keep that habit.
- **Fairness and bias:** the training data reflects the examples we chose. A model trained on narrow data may unfairly flag certain writing styles, dialects, or languages.
- **Human in the loop:** a prediction is advice, not a verdict. Do not block people or take action based only on this model.
- **Transparency:** the app shows a confidence score and states it can be wrong.
- **Misuse:** do not use this tool to profile or surveil individuals' private conversations.
- **Data sources:** the sample messages were written for this demo. If you use a public dataset, follow its license and cite it.

## 7. Future improvements
- Train on a larger dataset and compare with Naive Bayes or SVM
- Add multilingual support
- Add URL and phone-number features
- Add a feedback button so users can correct wrong predictions

## 8. Author
R Balaji Setty — [GitHub](https://github.com/settybalaji) · [LinkedIn](https://www.linkedin.com/in/r-balaji-setty-6a9961366)

## 9. License
MIT (add a `LICENSE` file if you publish).
# SWYNEXAIAPPLICATION
