# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Predict weather conditions using probabilistic/Bayesian reasoning based on observations
# Description: Experiment 22: Write a Python program to implement a probabilistic model that predicts weather conditions based on humidity and temperature observations.

humidity = "high"
temperature = "cool"
prior = {"Rain": 0.4, "Dry": 0.6}
p_humidity = {"Rain": {"high": 0.8, "low": 0.2},
              "Dry": {"high": 0.3, "low": 0.7}}
p_temp = {"Rain": {"cool": 0.7, "warm": 0.3},
          "Dry": {"cool": 0.4, "warm": 0.6}}

scores = {}
for weather in prior:
    scores[weather] = prior[weather] * p_humidity[weather][humidity] * p_temp[weather][temperature]

print("Observations:", humidity, "humidity,", temperature)
for weather in scores:
    print(weather, round(scores[weather] / sum(scores.values()), 3))
print("Prediction:", max(scores, key=scores.get))
