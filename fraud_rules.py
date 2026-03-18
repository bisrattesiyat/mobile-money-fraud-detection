</> python 
def detect_fraud(amount, frequency):
if amount > 10000 or frequency > 5:
   return "Suspicious Transaction"
return "Normal Transaction"

print(detect_fraud(15000,2))