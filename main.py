import pandas as pd
import numpy as np
df=pd.read_csv("house_price")
#print(df.to_string())
print(df.shape)
#removing dupliacates
df=df.drop_duplicates()
#removing irrelevant columns
df=df.drop(columns=["property_id"])
#standardize text
df["city"]=df["city"].str.strip().str.title()
df["locality"]=df["locality"].str.strip().str.title()
df["property_type"]=df["property_type"].str.strip().str.title()
df["parking"] = df["parking"].str.strip().str.title()
df["furnishing"]=df["furnishing"].str.strip().str.title()
#checking impossible values
df.loc[df["size_sqft"]<=0,'size_sqft']=np.nan
df.loc[df["bedrooms"]<=0,'bedrooms']=np.nan
df.loc[df["bathrooms"]<=0,'bathrooms']=np.nan
df.loc[df["floor_number"]<0,'floor_number']=np.nan
df.loc[df["total_floors"]<=0,'total_floors']=np.nan
df.loc[df["age_years"]<0,'age_years']=np.nan
df.loc[df["near_metro_km"]<0,'near_metro_km']=np.nan
df.loc[df["monthly_maintenance_inr"]<=0,'monthly_maintenance_inr']=np.nan
#removing invalid target rows
df=df.dropna(subset=["price_inr"])
df=df[df["price_inr"]>0]
#cleaning unknown in parking
df["parking"]=df["parking"].replace("Unknown",df["parking"].mode()[0])
df["furnishing"]=df["furnishing"].replace("Unknown",df["furnishing"].mode()[0])
df["city"]=df["city"].replace("Unknown",df["city"].mode()[0])
#finding missing values
#df=df.isnull().sum()
df=df.fillna({
    'city':df["city"].mode()[0],
    "locality":df["locality"].mode()[0],
    "property_type":df["property_type"].mode()[0],
    "size_sqft":df["size_sqft"].median(),
    "bedrooms":df["bedrooms"].median(),
    "bathrooms":df["bathrooms"].median(),
    "floor_number":df["floor_number"].median(),
    "total_floors":df["total_floors"].median(),
    "parking":df["parking"].mode()[0],
    "furnishing":df["furnishing"].mode()[0],
    "near_metro_km":df["near_metro_km"].mean(),
    "monthly_maintenance_inr":df["monthly_maintenance_inr"].median(),
    "age_years":df["age_years"].median()
})

#df=df.isnull().sum()
#removing rows using logical reference
df=df.loc[(df["floor_number"]) <= (df["total_floors"]) ]
#final check
print(df.shape)
print(df.isnull().sum())
print(df.duplicated().sum())

print(df["parking"].value_counts())
print(df["furnishing"].value_counts())
print(df["city"].value_counts())
df.to_csv("cleaned_real_estate.v.csv", index=False)
print(df)