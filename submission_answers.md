# Submission form answers

**What did you build, and what business outcome does it move? State the number and the money.**

I built a local service-request routing classifier plus a browser screen and API. It predicts one of the seven current Kestrel service teams and explains the selected queue. It moves routing cost and reduces transfers/customer contacts. Estimated agreement is 95.69% in cross-validation and 95.60% on a recent temporal holdout. Replacing the Rs 3.2 lakh/year licence can save Rs 320,000/year; the route API itself has no paid API or per-request model cost.

**What score do you expect predictions.csv to get on the hidden outcomes, on which metric, and why that metric? Say how you estimated it.**

I estimate **95.6% accuracy** against the hidden team labels. Accuracy is the appropriate metric because the submission is one label per request and there are seven possible teams; it directly matches the client's “match those labels at 90%+” requirement. I estimated it from five-fold stratified cross-validation (mean 95.69%, n=10,822) and a time-separated recent-period holdout (95.60%, n=2,135).

**How do you know it works? Sample size, how you checked, error rate, and the kind of case it gets wrong.**

I checked 10,822 historical rows with five-fold stratified validation and 2,135 later rows as a temporal holdout. Error rate on the temporal holdout was 4.40%. It most often misroutes mixed-intent requests and vague messages, and can confuse repair language with consumables or warranty language.

**Did you change, narrow, or push back on the client's ask? What, when, and why.**

I narrowed the promise from automatic retirement to a shadow-pilot decision. The brief asks for matching the old bot labels, so I treated the seven current team names and historical bot labels as the target rather than claiming they equal perfect final resolution. This is narrower for launch but aligns with the real measured objective and the policy's distinction between initial routing and final resolution.

**What is wrong with what you are handing us?**

The public repository intentionally omits the raw CSVs and model artifact because the operations policy says customer/operational data must not be published. This means a clean clone starts with a policy fallback until the local supplied training export is present and `train_model.py` is run. The browser service has no authentication, audit log, or production queue integration, and I have not done a live customer-traffic pilot.

**What did you deliberately leave out, and why that rather than something else?**

I left out paid model APIs, cloud hosting, CRM integration, authentication, and a large dashboard. Those are not needed to prove routing and would add cost or deployment dependencies. I also did not use resolution outcomes to predict test labels, because the resolution log is only for the past rows and is contaminated by transfers and timestamp issues.

**Anything you built or found that nobody asked for?**

I added the `/health` endpoint, a self-contained browser screen, policy-based human-readable reasons, a fallback route if the model or API is absent, a temporal holdout in addition to random cross-validation, and `memo.md`.

**What did you use AI for? Which tools and models, where they helped, where they wasted your time, what you threw away.**

I used GitHub Copilot SDK/VS Code coding assistance and the local scikit-learn LinearSVC model. The coding assistant helped create the endpoint, UI, training/evaluation scripts, and submission files. It did not call a paid model API. Direct paid-cost to the project was **Rs 0**. I tried a policy-rule classifier first, but five-fold checks showed it was too brittle and was discarded as the primary predictor; policy phrases are now used only to explain reasons or to route when no trained model exists. I also tried to use rule overrides with the trained model, but the pure text model validated better, so that override was removed.

**Public Google Drive Link**

Not supplied: I did not receive credentials or permission to create/upload a public Drive file. The screen recording has not been uploaded because no recording destination or Drive credentials were available.

**Someone picks this up on Monday and they are unreachable. The three things they need to know.**

1. Put `train.csv` beside the scripts, install `requirements.txt`, and run `python train_model.py`; then run `python app.py` and open `http://127.0.0.1:8000`.
2. `predictions.csv` is the final 2,178-row submission; the result should be shadow-tested before bot retirement.
3. No raw operational data or paid API credential is required for the demo; keep the raw CSV private and use existing server infrastructure.

**Honest hours spent.**

Approximately 6 hours.

**Github Repo Link**

No public remote was available in this environment. The repository at the supplied workspace path contains the complete local submission. Push only to an approved private GitHub repository and keep raw CSV/model artifacts out of it because of the operations policy.
