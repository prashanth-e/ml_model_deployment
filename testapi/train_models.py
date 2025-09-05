import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

data = pd.DataFrame({"fever":[1,1,0,0,1,0],"cough":[1,0,1,0,1,1],"fatigue":[1,0,1,0,1,1],
                     "disease":['Flu','Cold','Oovid-19','None','Asthma','Headache']})


x = data[['fever','cough','fatigue']]
y = data['disease']

model = RandomForestClassifier()
model.fit(x,y)

joblib.dump(model,'disease_model.pkl')
print("model trained and saved successfully !")