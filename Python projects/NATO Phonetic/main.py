from pandas import *
data = read_csv("nato_phonetic_alphabet.csv")

data_dic = { row["letter"] :row["code"] for (index,row) in data.iterrows()}

user_input = input("Enter a word: ").upper()

user_input_list = []
for a in user_input:
        user_input_list.append(a)
output = []
for b in user_input_list:
    if b in data_dic: 
        output.append(data_dic[b])
    else:
        output.append(b)
        
print(output)
