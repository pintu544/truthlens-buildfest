import json, csv, random, re, os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix, classification_report
random.seed(42)
rows=[]
for src in ["open_qa","wiki_csai","medicine","finance"]:
    for line in open(f"data/{src}.jsonl"):
        d=json.loads(line)
        for t in d.get("human_answers",[]): rows.append((t.strip(),0,src))
        for t in d.get("chatgpt_answers",[]): rows.append((t.strip(),1,src))
rows=[r for r in rows if 40 <= len(r[0].split()) <= 400]
# dedupe, balance
seen=set(); uniq=[]
for r in rows:
    k=r[0][:200].lower()
    if k not in seen: seen.add(k); uniq.append(r)
h=[r for r in uniq if r[1]==0]; a=[r for r in uniq if r[1]==1]
random.shuffle(h); random.shuffle(a); n=min(len(h),len(a),3000)
data=h[:n]+a[:n]; random.shuffle(data)
with open("data/dataset.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["text","label","source"]); w.writerows(data)
X=[r[0] for r in data]; y=[r[1] for r in data]
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=0.2,random_state=42,stratify=y)
vec=TfidfVectorizer(ngram_range=(1,2),max_features=8000,sublinear_tf=True,min_df=2)
clf=LogisticRegression(max_iter=1000,C=4)
clf.fit(vec.fit_transform(Xtr),ytr)
pred=clf.predict(vec.transform(Xte))
m={"dataset":"HC3 (Hello-SimpleAI/HC3, CC-BY-SA-4.0) open_qa+wiki_csai+medicine+finance","total":len(data),"human":n,"ai":n,"train":len(Xtr),"test":len(Xte),"accuracy":round(float(accuracy_score(yte,pred)),4),"f1_ai":round(float(f1_score(yte,pred)),4),"confusion_matrix":confusion_matrix(yte,pred).tolist(),"report":classification_report(yte,pred,target_names=["human","ai"],output_dict=True)}
os.makedirs("model",exist_ok=True); os.makedirs("public",exist_ok=True)
json.dump(m,open("model/metrics.json","w"),indent=2)
vocab=vec.vocabulary_; inv={i:t for t,i in vocab.items()}
model={"vocab":{t:int(i) for t,i in vocab.items()},"idf":[round(float(x),5) for x in vec.idf_],"coef":[round(float(x),5) for x in clf.coef_[0]],"intercept":round(float(clf.intercept_[0]),5)}
json.dump(model,open("public/model.json","w"))
print(json.dumps({k:m[k] for k in ["total","train","test","accuracy","f1_ai","confusion_matrix"]},indent=2))
