#setup
import pandas as pd
import numpy as np
df = pd.read_csv('vgsales.csv') 
#set sales couloumn
df['sales'] = df['NA_Sales']
for i in df.columns:
    if 'Sale' in i and i!= 'NA_Sales':
        df['sales']=  df['sales'] +df[i] 
#set data By Type
df['Year'] = df['Year'].fillna(df.groupby('Platform')['Year'].transform('median'))
df = df[df['Year'] >= 2010]

df['_']=df['Year']>=0

count = df.groupby('Platform')['_'].sum()
def select_metric(x):
    return x.mean() if (x.mean() / x.std()) >= 0.67 else x.median()

dataByType = df.groupby('Genre')['sales'].apply(select_metric).reset_index()
dataByPlatform = df.groupby('Platform')['sales'].apply(select_metric).reset_index()

#set  data by platform
SalesByCountry  = pd.DataFrame(
    {
        'Europe' : [sum(df['EU_Sales'])],
        'America' : [sum(df['NA_Sales'])]
    }
)


dataByType.to_csv('genreSales.csv',index=False)
SalesByCountry.to_csv('SetaSales.csv',index= False) 

def plot(x,y,title :str='Undifined',img:str = None,isShow:bool =True, xtitle :str= 'xlib',ytitle:str='ylib',label:str ='Mean Sales'):
    import matplotlib.pyplot as plt 
    fig, ax = plt.subplots()
    ax.bar(x.astype(str), y, label=label, color='red')
    ax.set_title(title)
    ax.legend() 
    ax.tick_params(axis='x', rotation=45)
    ax.set_xlabel(xtitle)
    ax.set_ylabel(ytitle)
    if(img is not None):
        plt.savefig(img,bbox_inches ='tight')
    if (isShow):
        plt.show()

plot(dataByPlatform['Platform'], dataByPlatform['sales'], 'Data by Platform', 'sales_by_platform.png', False, 'Platform', 'mean sales')
plot(dataByType['Genre'], dataByType['sales'], 'Data by Genre', 'genre.png', False, 'genre', 'mean sales')
plot(SalesByCountry.columns, SalesByCountry.iloc[0], 'Sales by Country', 'country.png', False, 'country', 'total sales')
plot(dataByType['Genre'], count, 'Games Count by Genre', 'genre_count.png', False, 'genre', 'total games','Genre by count')
genre_count = df.groupby('Genre')['_'].sum()
valid_platforms = count[count >= 30].index

top_platforms = dataByPlatform[dataByPlatform['Platform'].isin(valid_platforms)].sort_values(by='sales', ascending=False)
top_genres = dataByType.sort_values(by='sales', ascending=False)
sorted_countries = SalesByCountry.iloc[0].sort_values(ascending=False)

best_plat = top_platforms.iloc[0]
second_plat = top_platforms.iloc[1]

best_genre = top_genres.iloc[0]
second_genre = top_genres.iloc[1]

best_country = sorted_countries.index[0]
best_country_val = sorted_countries.iloc[0]
second_country = sorted_countries.index[1]
second_country_val = sorted_countries.iloc[1]

with open('result.txt', 'w+') as result:
    result.write(
        f'''=== EXECUTIVE SUMMARY (2010+) ===

1. RECOMMENDED PLATFORM: {best_plat['Platform']}
   - Typical Sales: {best_plat['sales']:.2f}M per game (based on {int(count[best_plat['Platform']])} games)
   - Runner-up: {second_plat['Platform']} ({second_plat['sales']:.2f}M per game)

2. RECOMMENDED GENRE: {best_genre['Genre']}
   - Typical Sales: {best_genre['sales']:.2f}M per game ({int(genre_count[best_genre['Genre']])} competing games)
   - Runner-up: {second_genre['Genre']} ({second_genre['sales']:.2f}M per game)

3. TARGET MARKET: {best_country}
   - Total Regional Sales: {best_country_val:.2f}M
   - Runner-up: {second_country} ({second_country_val:.2f}M)
'''
    )
