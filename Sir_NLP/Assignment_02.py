##Assignment No.02##

#Title:Assignment to implement Bag of Words and TFIDF using Gensim library.
import gensim
from gensim import corpora
from gensim.utils import simple_preprocess

text2 = ["""I love programming
         Python is my favorite programming language.
         Programming allows me to solve real-world problems."""]

tokens2 = [[item for item in line.split()] for line in text2]
g_dict2 = corpora.Dictionary(tokens2)

print("The dictionary has: " + str(len(g_dict2)) + " tokens\n")
print(g_dict2.token2id)

g_bow2 = [g_dict2.doc2bow(token, allow_update=True) for token in tokens2]
print("Bag of Words : ", g_bow2)

text3 = ["""I love programming
         Python is my favorite programming language.
         Programming allows me to solve real-world problems."""]

g_dict3 = corpora.Dictionary([simple_preprocess(line) for line in text3])
g_bow3 = [g_dict3.doc2bow(simple_preprocess(line)) for line in text3]

print("\nDictionary : ")
for item in g_bow3:
    print([[g_dict3[id], freq] for id, freq in item])


    
##OUTPUT##
'''
The dictionary has: 15 tokens

{'I': 0, 'Programming': 1, 'Python': 2, 'allows': 3, 'favorite': 4, 'is': 5, 'language.': 6, 'love': 7, 'me': 8, 'my': 9, 'problems.': 10, 'programming': 11, 'real-world': 12, 'solve': 13, 'to': 14}
Bag of Words :  [[(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (8, 1), (9, 1), (10, 1), (11, 2), (12, 1), (13, 1), (14, 1)]]

Dictionary : 
[['allows', 1], ['favorite', 1], ['is', 1], ['language', 1], ['love', 1], ['me', 1], ['my', 1], ['problems', 1], ['programming', 3], ['python', 1], ['real', 1], ['solve', 1], ['to', 1], ['world', 1]]

'''