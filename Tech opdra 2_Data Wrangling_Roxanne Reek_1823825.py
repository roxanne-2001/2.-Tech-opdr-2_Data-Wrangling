#importen van pandas
import pandas as pd

#CSV bestand in laden
df = pd.read_csv("/Users/roxannereek/Downloads/movie_plots.csv")

 # Geeft informatie over de eerste rij & column
print(df.info())

#print de column Origin/Ethnicity
print(df["Origin/Ethnicity"].value_counts())  

#selecteert alleen de rij met Bollywood films & Turkish films na 2000
subset = df[(df["Origin/Ethnicity"] == "Bollywood") | ((df["Origin/Ethnicity"] == "Turkish") & (df["Release Year"] > 2000))]


#Maak een nieuwe kolom
df["nieuw"] = df["Title"] + " " + df["Release Year"].astype(str) + " " + df["Origin/Ethnicity"] + " " + df["Plot"]
print(df)

# Verandert de naam in de kolom
df.rename(columns={"Release Year": "Year", "Origin/Ethnicity": "Origin" }, inplace=True)

#------- einde basis code --------

#------ Begin challenging assignment -------

#nieuwe kolom toevoegen met de naam kimono
df['kimono'] = df['Plot'].str.contains('kimono')  # True/False
kimono_counts = df.groupby('Origin')['kimono'].sum()
print(kimono_counts)

# Online hulp gehad bij deze code vraag 10 & 11 heb ik met behulp van chatgpt gemaakt
def add_word_present(df, word):
   
    # \b = word boundary, case=False maakt het niet hoofdlettergevoelig
    df[word] = df['Plot'].str.contains(rf'\b{word}\b', case=False, regex=True).astype(int)
    return df

def compare_origins(word):
    add_word_present(df, word)
    
    proportions = df.groupby("Origin")[word].mean()
    
    print(f"Proportion of movies containing '{word}' by origin:")
    print(proportions)


