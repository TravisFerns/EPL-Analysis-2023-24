import pandas as pd

df = pd.read_csv("pl_23-24.csv")

print(df.head())
print("---")
print(df.shape)
print("---")
print(df.columns.tolist())

#how many players per position
print(df['Position'].value_counts())
print("---")

#which colums have missing data and how much
print(df.isnull().sum())
print("---")

#Basic stats
print(df[['Name','Goals','Assists','Appearances']].sort_values('Goals',ascending=False).head(10))

#most creative players
forwards = df[df['Position'] == 'Forward']
print(forwards[['Name','Goals','Assists','Shots','Appearances']].sort_values('Goals',ascending=False).head(10))
print("---")

#midfielder with most assists
Mids = df[df['Position'] == 'Midfielder']
print(Mids[['Name','Assists','Passes','Appearances']].sort_values('Assists', ascending=False).head(10))
print("---")

#conversion rate analysis
forwards_clean = forwards[forwards['Shots']>20].copy()
forwards_clean['Conversion Rate %'] = (forwards_clean['Goals'] / forwards_clean['Shots'] * 100).round(1)
print(forwards_clean[['Name','Goals','Shots','Conversion Rate %']].sort_values('Conversion Rate %',ascending=False).head(10))

# Erling Haaland topped the scoring charts with 27 goals but ranked 9th in conversion rate at 22.3% — Jean-Philippe Mateta was the most clinical striker in the league, converting 34.8% of his shots despite playing for a mid-table side."

#most effecient mids -  assists per appearances
mids_clean = Mids[Mids['Appearances']>10].copy()
mids_clean['Assists per game'] = (mids_clean['Assists'] / mids_clean['Appearances']).round(2)
print(mids_clean[['Name','Assists','Appearances','Assists per game']].sort_values('Assists per game',ascending=False).head(10))

#Despite playing only 18 of 38 games due to injury, Kevin De Bruyne had the highest assists-per-game ratio among midfielders at 0.56 — nearly double the second placed Jacob Murphy at 0.33. When fit, he was the most creative midfielder in the league by far

#Best aerial defenders(min. 20 apps)
defs = df[df['Position'] == 'Defender']
defs_clean = defs[defs['Appearances']>20].copy()
defs_clean['Aerial win %'] = (defs_clean['Aerial battles won']/(defs_clean['Aerial battles won'] + defs_clean['Aerial battles lost']) * 100).round(1)
print(defs_clean[['Name','Appearances','Aerial battles won','Aerial battles lost','Aerial win %']].sort_values('Aerial win %',ascending=False).head(10))

# Virgil van Dijk was the most dominant aerial defender in 2023-24, winning 81.4% of his aerial battles across 36 appearances. James Tarkowski faced the most aerial pressure of any defender (100 total aerial battles) yet still maintained a 70% win rate — the highest workload of any centre-back in the dataset.

# Most agressive players
df_cards = df[df['Appearances']>15].copy()
df_cards['Cards per game'] = ((df_cards['Yellow cards'] + df_cards['Red cards']) / df_cards['Appearances']).round(2)
print(df_cards[['Name','Appearances','Yellow cards','Red cards','Position','Cards per game']].sort_values('Cards per game',ascending=False).head(10))

# Marc Cucurella was the most carded player in the 2023-24 EPL season relative to appearances, averaging 0.48 cards per game — nearly one every two matches. 8 of the top 10 most carded players were defenders or defensive midfielders, reflecting the physical nature of holding and defensive roles."

# Most creative players
chances_cre = df[df['Appearances'] > 15].copy()
chances_cre['Creativity Score'] = (chances_cre['Big Chances Created'] + chances_cre['Assists'])
print(chances_cre[['Name', 'Position', 'Appearances', 'Big Chances Created', 'Assists', 'Creativity Score']].sort_values('Creativity Score', ascending=False).head(10))

# Mohamed Salah was the most creative player in the 2023-24 EPL season with a combined creativity score of 32 (big chances created + assists). Kevin De Bruyne ranked second with 31 despite playing just 18 appearances — underlining his exceptional influence when fit.

#VIZUALIZATION
import matplotlib.pyplot as plt

#Conversion rate Bar Chart
top_forwards = forwards_clean.sort_values('Conversion Rate %', ascending=False).head(10)
plt.figure(figsize=(10,6))
plt.barh(top_forwards['Name'], top_forwards['Conversion Rate %'], color = 'steelblue')
plt.xlabel('Conversion Rate %')
plt.ylabel('Most Clinical Strikers - EPL 23-24')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

mids_clean = mids_clean.sort_values('Assists per game',ascending=False).head(10)
plt.figure(figsize=(10,6))
plt.barh(mids_clean['Name'],mids_clean['Assists per game'],color = 'tomato')
plt.xlabel('Assists per Game')
plt.ylabel('Most Effecient Midfielders EPL 23-24')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

defs_clean = defs_clean.sort_values('Aerial win %',ascending=False).head(10)
plt.figure(figsize=(10,6))
plt.barh(defs_clean['Name'],defs_clean['Aerial win %'],color = 'mediumseagreen')
plt.xlabel('Aerial win %')
plt.ylabel('Best Aerial Defenders EPL 23-24')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

df_cards = df_cards.sort_values('Cards per game',ascending=False).head(10)
plt.figure(figsize=(10,6))
plt.barh(df_cards['Name'],df_cards['Cards per game'],color = 'cornflowerblue')
plt.xlabel('Cards Per Game')
plt.ylabel('Most Agressive players EPL 23-24')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

chances_cre = chances_cre.sort_values('Creativity Score',ascending=False).head(10)
plt.figure(figsize=(10,6))
plt.barh(chances_cre['Name'],chances_cre['Creativity Score'],color = 'mediumpurple')
plt.xlabel('Creativity Score')
plt.ylabel('Most Creative players EPL 23-24')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

# Export cleaned data for Tableau 
df.to_csv("epl_clean.csv", index = False)

forwards_clean.to_csv("forwards_clean.csv", index=False)
mids_clean.to_csv("mids_clean.csv", index=False)
defs_clean.to_csv("defs_clean.csv", index=False)
