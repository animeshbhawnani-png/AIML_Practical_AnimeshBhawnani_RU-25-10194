# Name: Animesh Bhawnani
# ERP: RU-25-10194
# Question: Implement a Bayesian Network (e.g., Burglary-Alarm problem) to compute joint probabilities
# Description: Experiment 20: Write a Python program (using probability tables or a library such as pgmpy) to implement a simple Bayesian Network (e.g., the Burglary-Alarm problem) and compute joint and posterior probabilities.

# Burglary and earthquake are independent causes of an alarm.
burglary = {True: 0.001, False: 0.999}
earthquake = {True: 0.002, False: 0.998}
alarm = {(True, True): 0.95, (True, False): 0.94,
         (False, True): 0.29, (False, False): 0.001}

total_alarm = 0
burglary_alarm = 0
for b in burglary:
    for e in earthquake:
        joint = burglary[b] * earthquake[e] * alarm[b, e]
        print(f"P(B={b}, E={e}, Alarm=True) = {joint:.9f}")
        total_alarm += joint
        if b:
            burglary_alarm += joint

print("P(Burglary | Alarm):", round(burglary_alarm / total_alarm, 4))
