import seaborn as sns
import pandas as pd

DATA_DIR = "./Data/train.csv"
pd.set_option('display.max_columns',None)
class predicaoT:
    def __init__(self,
                 vivos={'Quantidade':0,'Homem':0,'Mulher':0},
                 mortos={'Quantidade':0,'Homem':[],'Mulher':0},
                 i=0
                 ):
        df = pd.read_csv(DATA_DIR)
        for index in df.columns:
            print(index,end=" == ")
        print("\n","-"*20)
        print("Começando a análise:: ")
        print("1° Número de mortos e sobreviventes")
        sexoPessoas = (df.groupby("Sex")['Survived'].value_counts())
        for index,values in sexoPessoas.items():
            print(f"Sexo {index[0]}, vivos {values}") if index[1] == 1 else print(f"Sexo {index[0]}, mortos {values}")
            print()

        print("\n","-"*20)
        print("2° Influência da classe:: ")
        classePessoas = (df.groupby('Survived')['Pclass'].value_counts())
        for index, values in classePessoas.items():
            print(f'Classe:: {index[1]}, Sobreviventes: {values}') if index[0] == 1 else print(f"Classe:: {index[1]}, Mortos {values}")

        print("\n","-"*20)
        print("3° Média de idade")
        mediaIdade = (df.groupby('Survived')['Age'].mean())
        print(f"Idade média das pessoas que morreram {mediaIdade[0]:.0f} e a das pessoas que sobreviveram {mediaIdade[1]:.0f}")

if __name__ == "__main__":
    t = predicaoT()