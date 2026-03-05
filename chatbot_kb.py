"""
Knowledge base and response logic for the in-page chatbot.
All offline — no external APIs required.
"""
import re

# ---------------------------------------------------------------------------
# Knowledge base
# ---------------------------------------------------------------------------
KB = {
    # ── Subjects ────────────────────────────────────────────────────────────
    "quantitative analysis": (
        "📊 **Quantitative Analysis** is the use of mathematical and statistical methods "
        "to evaluate financial instruments, markets, and risk. Quants build models for "
        "options pricing, portfolio optimisation, risk management, and algorithmic trading. "
        "Key tools include stochastic calculus, Monte Carlo simulation, and time-series analysis."
    ),
    "data science": (
        "🔬 **Data Science** combines statistics, programming, and domain knowledge to extract "
        "insights from data. It covers the full pipeline: data collection, cleaning, "
        "exploratory analysis, modelling, and communicating results. Common tools include "
        "Python (pandas, NumPy), SQL, and visualisation libraries like Matplotlib and Tableau."
    ),
    "machine learning": (
        "🤖 **Machine Learning** is a branch of AI where algorithms learn patterns from data "
        "instead of being explicitly programmed. It includes supervised learning (regression, "
        "classification), unsupervised learning (clustering, dimensionality reduction), and "
        "reinforcement learning. Popular frameworks are scikit-learn, TensorFlow, and PyTorch."
    ),
    "python": (
        "🐍 **Python** is a high-level, general-purpose programming language known for its "
        "clean syntax and large ecosystem. It is the dominant language for data science, "
        "machine learning, web development (Flask, Django), and automation. Libraries like "
        "pandas, NumPy, and scikit-learn make it the go-to tool for analysts and engineers."
    ),
    "python programming": (
        "🐍 **Python Programming** covers writing clean, efficient Python code — from basics "
        "like loops and functions, through OOP, to advanced topics like decorators, async "
        "programming, and packaging. Python is used everywhere: web APIs, data pipelines, "
        "ML models, scripting, and DevOps automation."
    ),
    "statistics": (
        "📐 **Statistics** is the science of collecting, analysing, and interpreting data. "
        "It underpins every quantitative field. Core topics: descriptive statistics, "
        "probability distributions, hypothesis testing, confidence intervals, regression "
        "analysis, and Bayesian inference. Software tools include R, SPSS, and Python (SciPy)."
    ),
    "sql": (
        "🗄️ **SQL (Structured Query Language)** is the standard language for querying and "
        "managing relational databases. Key concepts: SELECT, JOIN, GROUP BY, window functions, "
        "indexes, and stored procedures. It is a core skill for data analysts, engineers, "
        "and backend developers."
    ),
    "sql & databases": (
        "🗄️ **SQL & Databases** covers both the query language and the systems that store data. "
        "Topics range from basic SELECT statements to advanced query optimisation, database "
        "design (normalisation), and modern systems like PostgreSQL, MongoDB, and Snowflake."
    ),
    "cybersecurity": (
        "🔒 **Cybersecurity** is the practice of protecting systems, networks, and data from "
        "digital attacks. It spans ethical hacking, penetration testing, network defence, "
        "cryptography, incident response, and compliance. Key certifications include "
        "CompTIA Security+, CEH, and CISSP."
    ),
    "web development": (
        "🌐 **Web Development** is the building of websites and web applications. Front-end "
        "covers HTML, CSS, and JavaScript (React, Vue). Back-end covers servers, APIs, and "
        "databases (Node.js, Django, Flask). Full-stack developers work across both layers."
    ),
    "business finance": (
        "💼 **Business Finance** covers how organisations manage money — budgeting, financial "
        "modelling, investment analysis, accounting, and valuation. Topics include financial "
        "statements, DCF analysis, capital markets, and trading strategies."
    ),
    "graphic design": (
        "🎨 **Graphic Design** is the visual communication of ideas through typography, imagery, "
        "colour, and layout. Software tools include Adobe Photoshop, Illustrator, and Figma. "
        "Design disciplines include logo design, branding, UI/UX, and print media."
    ),
    "musical instruments": (
        "🎸 **Musical Instruments** courses teach you to play an instrument from scratch or "
        "improve technique. Popular categories include guitar (acoustic, electric, bass), "
        "piano/keyboard, drums, violin, and music theory fundamentals."
    ),

    # ── Quantitative Finance terms ──────────────────────────────────────────
    "black-scholes": (
        "📈 **Black-Scholes Model** is a mathematical model for pricing European options. "
        "It calculates the theoretical price of an option using five inputs: current stock "
        "price, strike price, time to expiry, risk-free rate, and volatility (sigma). "
        "Developed by Fischer Black, Myron Scholes, and Robert Merton (Nobel Prize 1997)."
    ),
    "black scholes": (
        "📈 **Black-Scholes Model** is a mathematical model for pricing European options. "
        "It calculates the theoretical price using: stock price, strike price, time to expiry, "
        "risk-free rate, and implied volatility. It assumes constant volatility and no dividends."
    ),
    "options": (
        "📋 **Options** are financial derivatives giving the holder the right (but not the "
        "obligation) to buy (call) or sell (put) an asset at a specified strike price before "
        "expiry. Options are used for hedging risk and speculation. Key metrics are the Greeks: "
        "Delta, Gamma, Theta, Vega, and Rho."
    ),
    "options pricing": (
        "💲 **Options Pricing** determines the fair value of an option contract. The most "
        "famous model is Black-Scholes (1973). Pricing depends on: intrinsic value, time value, "
        "implied volatility, interest rates, and dividends. Other models include Binomial Trees "
        "and Monte Carlo simulation."
    ),
    "derivatives": (
        "⚖️ **Derivatives** are financial contracts whose value derives from an underlying asset "
        "(stocks, bonds, currencies, commodities). Types include options, futures, forwards, "
        "and swaps. They are used for hedging, speculation, and arbitrage."
    ),
    "monte carlo": (
        "🎲 **Monte Carlo Simulation** uses random sampling to model uncertainty and estimate "
        "outcomes in complex systems. In finance, it simulates thousands of possible price paths "
        "to price derivatives, estimate VaR, and stress-test portfolios. Named after the Monte "
        "Carlo casino — a metaphor for randomness."
    ),
    "var": (
        "📉 **Value at Risk (VaR)** measures the maximum potential loss of a portfolio over a "
        "given time horizon at a specified confidence level (e.g., 95% or 99%). For example, "
        "a 1-day 99% VaR of $1M means there is a 1% chance of losing more than $1M in a day. "
        "Methods: Historical simulation, Variance-Covariance, Monte Carlo."
    ),
    "value at risk": (
        "📉 **Value at Risk (VaR)** is a risk measure estimating the worst expected loss over "
        "a time period at a given confidence level. Widely used by banks and regulators (Basel). "
        "Limitations: it does not capture tail risk beyond the confidence threshold — "
        "this is addressed by Expected Shortfall (CVaR)."
    ),
    "portfolio optimization": (
        "📊 **Portfolio Optimisation** finds the best mix of assets to maximise return for "
        "a given level of risk (or minimise risk for a given return). Based on Markowitz's "
        "Modern Portfolio Theory (1952). The efficient frontier shows all optimal portfolios. "
        "Extensions: Black-Litterman model, risk parity."
    ),
    "arbitrage": (
        "💹 **Arbitrage** is the simultaneous buying and selling of the same asset in different "
        "markets to profit from price differences with zero risk. In practice, pure arbitrage "
        "is rare — statistical arbitrage exploits temporary price divergences between "
        "correlated securities using quantitative models."
    ),
    "volatility": (
        "📊 **Volatility** measures how much an asset's price fluctuates over time. "
        "Historical volatility is calculated from past prices. Implied volatility is derived "
        "from current option prices and reflects market expectations. The VIX index tracks "
        "implied volatility on the S&P 500 and is called the 'fear gauge'."
    ),
    "hedging": (
        "🛡️ **Hedging** is taking an offsetting position to reduce the risk of adverse price "
        "movements. For example, an airline buys oil futures to hedge against fuel price rises. "
        "Common hedging instruments: options, futures, forwards, and swaps."
    ),
    "algorithmic trading": (
        "⚡ **Algorithmic Trading** uses computer programs to execute trades automatically "
        "based on pre-defined rules or ML models. Strategies include market-making, trend "
        "following, mean reversion, and statistical arbitrage. High-frequency trading (HFT) "
        "operates on millisecond timescales."
    ),
    "fixed income": (
        "🏦 **Fixed Income** refers to debt instruments that pay regular (fixed) interest — "
        "bonds, Treasury bills, corporate bonds. Key concepts: yield, duration, convexity, "
        "credit spread, and yield curve. Pricing uses discounted cash flow (DCF) analysis."
    ),
    "stochastic calculus": (
        "∫ **Stochastic Calculus** extends calculus to systems with randomness. In finance, "
        "it models the random evolution of asset prices (Brownian motion, Itô's lemma). "
        "It is the mathematical foundation for the Black-Scholes equation and interest rate models."
    ),
    "greeks": (
        "🔢 **The Greeks** measure an option's sensitivity to market variables: "
        "**Delta** (sensitivity to price), **Gamma** (rate of change of Delta), "
        "**Theta** (time decay), **Vega** (sensitivity to volatility), "
        "**Rho** (sensitivity to interest rates). Traders use Greeks to manage risk."
    ),

    # ── ML / Data Science terms ─────────────────────────────────────────────
    "neural network": (
        "🧠 **Neural Networks** are ML models inspired by the human brain, made of layers of "
        "interconnected nodes (neurons). Input → hidden layers → output. Deep learning uses "
        "many hidden layers. Applications: image recognition, NLP, speech, and generative AI."
    ),
    "deep learning": (
        "🧠 **Deep Learning** is a subset of machine learning using neural networks with many "
        "layers. It excels at pattern recognition in images, text, and audio. Key architectures: "
        "CNNs (images), RNNs/LSTMs (sequences), Transformers (NLP), and GANs (generation)."
    ),
    "regression": (
        "📉 **Regression** predicts a continuous numerical output from input features. "
        "Linear regression fits a straight line; polynomial and non-linear regression fit "
        "curves. Used in finance (price prediction), economics, and science. "
        "Evaluated with R², RMSE, and MAE."
    ),
    "classification": (
        "🏷️ **Classification** is a supervised ML task that predicts a discrete category. "
        "Algorithms: Logistic Regression, Decision Trees, Random Forests, SVMs, and Neural "
        "Networks. Evaluated with accuracy, precision, recall, F1 score, and AUC-ROC."
    ),
    "clustering": (
        "🔵 **Clustering** is an unsupervised ML technique that groups similar data points "
        "together without predefined labels. Algorithms: K-Means, DBSCAN, Hierarchical "
        "Clustering. Used for customer segmentation, anomaly detection, and data exploration."
    ),
    "nlp": (
        "💬 **Natural Language Processing (NLP)** enables computers to understand and generate "
        "human language. Tasks: text classification, sentiment analysis, named entity "
        "recognition, machine translation, and question answering. Key models: BERT, GPT, "
        "and Transformer architectures."
    ),
    "natural language processing": (
        "💬 **Natural Language Processing (NLP)** is a field of AI focused on human language. "
        "Applications: chatbots, translation, summarisation, and search. Libraries: spaCy, "
        "NLTK, Hugging Face Transformers. Modern NLP is dominated by large language models (LLMs)."
    ),
    "random forest": (
        "🌳 **Random Forest** is an ensemble method that builds many decision trees and "
        "combines their predictions (majority vote for classification, average for regression). "
        "It is robust to overfitting and handles missing data well. Feature importance is a "
        "useful byproduct."
    ),
    "overfitting": (
        "⚠️ **Overfitting** occurs when a model learns the training data too well — including "
        "noise — and performs poorly on new data. Solutions: regularisation (L1/L2), dropout, "
        "cross-validation, early stopping, and using more training data."
    ),
    "cross validation": (
        "✅ **Cross-Validation** is a technique to evaluate model performance on unseen data. "
        "K-fold CV splits data into K subsets, training on K-1 and testing on 1, rotating "
        "through all folds. It gives a more reliable performance estimate than a single "
        "train/test split."
    ),
    "feature engineering": (
        "🛠️ **Feature Engineering** is creating informative input variables for ML models "
        "from raw data. Techniques: encoding categorical variables, scaling, log transforms, "
        "interaction terms, and domain-specific aggregations. Good features often matter more "
        "than the choice of algorithm."
    ),
    "gradient boosting": (
        "🚀 **Gradient Boosting** builds an ensemble of decision trees sequentially, each "
        "correcting the errors of the previous. Implementations: XGBoost, LightGBM, CatBoost. "
        "These are among the best-performing algorithms on tabular data and dominate Kaggle competitions."
    ),
    "xgboost": (
        "🚀 **XGBoost** (Extreme Gradient Boosting) is a highly optimised gradient boosting "
        "library. It is fast, handles missing values, and provides regularisation to prevent "
        "overfitting. It won many Kaggle competitions and is widely used in production ML systems."
    ),
    "transformer": (
        "🔄 **Transformer** is a neural network architecture introduced in 'Attention is All "
        "You Need' (2017). It uses self-attention to process sequences in parallel, enabling "
        "large language models like BERT and GPT. It revolutionised NLP and is now applied "
        "to images (Vision Transformers) and audio."
    ),

    # ── Programming / DB terms ──────────────────────────────────────────────
    "pandas": (
        "🐼 **pandas** is a Python library for data manipulation and analysis. It provides "
        "DataFrames (2D tables) and Series (1D arrays). Key operations: filtering, groupby, "
        "merge/join, pivot tables, and time-series handling. It is the backbone of data science "
        "workflows in Python."
    ),
    "numpy": (
        "🔢 **NumPy** is Python's core numerical computing library. It provides multi-dimensional "
        "arrays and fast mathematical operations (vectorised). It underpins pandas, scikit-learn, "
        "and TensorFlow. Key features: broadcasting, linear algebra, Fourier transforms."
    ),
    "flask": (
        "🌐 **Flask** is a lightweight Python web framework. It is 'micro' — minimal built-in "
        "features — but highly extensible via plugins. Used for REST APIs, web apps, and "
        "microservices. This very app is built with Flask!"
    ),
    "sql join": (
        "🔗 **SQL JOINs** combine rows from two or more tables based on a related column. "
        "Types: INNER JOIN (matching rows only), LEFT JOIN (all left + matching right), "
        "RIGHT JOIN, FULL OUTER JOIN, and CROSS JOIN. Mastering JOINs is essential for "
        "working with relational databases."
    ),
    "docker": (
        "🐳 **Docker** is a platform for packaging applications and their dependencies into "
        "containers — lightweight, portable units that run consistently across environments. "
        "Key concepts: images, containers, Dockerfile, docker-compose. Enables reproducible "
        "deployments and microservices architecture."
    ),
    "api": (
        "🔌 **API (Application Programming Interface)** defines how software components "
        "communicate. REST APIs use HTTP methods (GET, POST, PUT, DELETE) and JSON. "
        "They are the standard way for web apps, mobile apps, and services to exchange data."
    ),

    # ── Cybersecurity terms ─────────────────────────────────────────────────
    "penetration testing": (
        "🔓 **Penetration Testing (Pen Testing)** is an authorised simulated cyberattack to "
        "find vulnerabilities before malicious hackers do. Phases: reconnaissance, scanning, "
        "exploitation, and reporting. Tools: Kali Linux, Metasploit, Burp Suite, Nmap."
    ),
    "ethical hacking": (
        "🎯 **Ethical Hacking** is legally breaking into systems to find security weaknesses. "
        "Ethical hackers (white hats) have written permission and report findings to the owner. "
        "It is the core skill for security certifications like CEH and OSCP."
    ),
    "encryption": (
        "🔐 **Encryption** converts readable data (plaintext) into an unreadable format "
        "(ciphertext) using an algorithm and key. Symmetric encryption (AES) uses the same key "
        "for encryption and decryption. Asymmetric encryption (RSA) uses a public/private key pair. "
        "Used in HTTPS, file security, and messaging apps."
    ),
    "firewall": (
        "🛡️ **Firewall** is a network security system that monitors and controls incoming and "
        "outgoing traffic based on security rules. Types: packet filtering, stateful inspection, "
        "application layer (WAF), and next-generation firewalls (NGFW)."
    ),
    "cryptography": (
        "🔑 **Cryptography** is the science of securing information through codes. "
        "Modern cryptography: symmetric (AES, 3DES), asymmetric (RSA, ECC), hash functions "
        "(SHA-256, MD5), and digital signatures. It underpins HTTPS, blockchain, and secure "
        "messaging."
    ),

    # ── Statistics terms ────────────────────────────────────────────────────
    "hypothesis testing": (
        "🧪 **Hypothesis Testing** is a statistical method to determine if an observed effect "
        "is real or due to chance. Steps: state null (H₀) and alternative (H₁) hypotheses, "
        "choose significance level (α, typically 0.05), compute test statistic and p-value, "
        "then reject or fail to reject H₀."
    ),
    "p-value": (
        "📊 **P-value** is the probability of observing results at least as extreme as the "
        "data, assuming the null hypothesis is true. A p-value < 0.05 is conventionally "
        "considered statistically significant. Note: p-value does NOT measure the probability "
        "that the null hypothesis is true."
    ),
    "bayesian": (
        "🔄 **Bayesian Statistics** updates probability estimates as new evidence arrives, "
        "using Bayes' theorem: P(A|B) = P(B|A) × P(A) / P(B). Unlike frequentist stats, "
        "it incorporates prior beliefs. Applications: ML (Bayesian networks), A/B testing, "
        "spam filtering, and medical diagnostics."
    ),
    "standard deviation": (
        "📏 **Standard Deviation** measures the spread (dispersion) of data around the mean. "
        "A low SD means data points are close to the mean; a high SD means they are spread out. "
        "It is the square root of variance. In finance, SD is used as a measure of asset risk."
    ),
    "correlation": (
        "🔗 **Correlation** measures the strength and direction of the linear relationship "
        "between two variables, ranging from -1 (perfect negative) to +1 (perfect positive). "
        "Pearson correlation is most common. Remember: correlation does not imply causation."
    ),
    "central limit theorem": (
        "📊 **Central Limit Theorem (CLT)** states that the sampling distribution of the mean "
        "approaches a normal distribution as sample size increases, regardless of the "
        "population's distribution. It underpins many statistical tests and confidence intervals."
    ),
}

# ---------------------------------------------------------------------------
# Patterns and matching
# ---------------------------------------------------------------------------
GREETINGS = {"hi", "hello", "hey", "hiya", "greetings", "good morning",
             "good afternoon", "good evening", "sup", "what's up"}

HELP_WORDS = {"help", "what can you do", "commands", "topics", "how do i use this"}

DEFINE_PATTERNS = re.compile(
    r"^(?:what(?:'s| is| are)\s+(?:a\s+|an\s+|the\s+)?|"
    r"define\s+|explain\s+|tell me about\s+|describe\s+|"
    r"meaning of\s+|definition of\s+)(.*)", re.I
)

COURSE_PATTERNS = re.compile(
    r"(?:show|find|search|what|which|recommend|suggest).*?courses?\s+(?:on|about|for|in|covering)?\s*(.*)|"
    r"courses?\s+(?:on|about|for|in|covering)\s+(.*)",
    re.I
)


def _find_term(text):
    """Return the KB entry whose key is most specifically present in text."""
    text_lower = text.lower()
    # Exact multi-word matches first (longest key wins)
    candidates = [(k, v) for k, v in KB.items() if k in text_lower]
    if candidates:
        return max(candidates, key=lambda x: len(x[0]))[1]
    return None


def get_response(message: str) -> str:
    msg = message.strip()
    msg_lower = msg.lower()

    # Greetings
    if msg_lower in GREETINGS or any(g in msg_lower for g in GREETINGS):
        return (
            "👋 Hi there! I can help you understand topics and terms in this catalog.\n\n"
            "Try asking:\n"
            "• *What is Quantitative Analysis?*\n"
            "• *Define Black-Scholes*\n"
            "• *Explain machine learning*\n"
            "• *What is a p-value?*\n"
            "• *Tell me about Docker*"
        )

    # Help
    if any(h in msg_lower for h in HELP_WORDS):
        return (
            "📚 **I can define and explain terms across all 11 subjects:**\n\n"
            "**Subjects:** Quantitative Analysis, Data Science, Machine Learning, "
            "Python, Statistics, SQL & Databases, Cybersecurity, Web Development, "
            "Business Finance, Graphic Design, Musical Instruments\n\n"
            "**Key terms I know:** Options, Black-Scholes, Monte Carlo, VaR, "
            "Neural Networks, Regression, Clustering, NLP, pandas, SQL JOINs, "
            "Encryption, Hypothesis Testing, and many more.\n\n"
            "Just ask: *What is [term]?* or *Define [term]*"
        )

    # "define X" / "what is X" patterns
    m = DEFINE_PATTERNS.match(msg)
    if m:
        term = m.group(1).strip().rstrip('?').lower()
        entry = _find_term(term) or _find_term(msg_lower)
        if entry:
            return entry
        return (
            f"🤔 I don't have a definition for **\"{m.group(1).strip()}\"** yet. "
            f"Try asking about one of the subjects or key terms — type *help* to see what I know."
        )

    # "courses on X" patterns
    m2 = COURSE_PATTERNS.search(msg)
    if m2:
        topic = (m2.group(1) or m2.group(2) or "").strip().rstrip('?')
        if topic:
            return (
                f"🔍 To find courses on **\"{topic}\"**, type it into the search bar above "
                f"and click **Recommend**. I'll show you the most similar courses with popularity ratings!"
            )

    # Plain keyword scan
    entry = _find_term(msg_lower)
    if entry:
        return entry

    # Fallback
    return (
        "🤷 I didn't quite catch that. Try asking:\n"
        "• *What is [subject or term]?*\n"
        "• *Define [term]*\n"
        "• *Explain [topic]*\n\n"
        "Type **help** to see all topics I can explain."
    )
