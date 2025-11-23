import nltk
nltk.download()
from nltk.book import *
nltk.download('wordnet')
import nltk.tokenize
import string

print(texts())                                                          #ερώτηση 1α
richness6=len(set(text6)) / len(text6)                                  #πλουσιότητα λεξιλογίου κείμενο 6
launcelot=text6.count("LAUNCELOT")                                      #συχνότητα εμφάνισης λέξης "LAUNCELOT"
launcelot_percentage=100*text6.count("LAUNCELOT")/len(text6)            #ποσοστό συχνότητας εμφάνισης λέξης "LAUNCELOT" επί του λεξιλογίου
richness5=len(set(text5)) / len(text5)                                  #πλουσιότητα λεξιλογίου κείμενο 5
omg=text5.count("omg")                                                  #συχνότητα εμφάνισης λέξης "omg"
omg_percentage=100*text5.count("omg")/len(text5)                        #ποσοστό συχνότητας εμφάνισης λέξης "omg" επί του λεξιλογίου
OMG=text5.count("OMG")                                                  #συχνότητα εμφάνισης λέξης "OMG"
OMG_percentage=100*text5.count("OMG")/len(text5)                        #ποσοστό συχνότητας εμφάνισης λέξης "OMG" επί του λεξιλογίου
lol=text5.count("lol")                                                  #συχνότητα εμφάνισης λέξης "lol"
lol_percentage=100*text5.count("lol")/len(text5)                        #ποσοστό συχνότητας εμφάνισης λέξης "lol" επί του λεξιλογίου
print(richness6)
print(launcelot)
print(launcelot_percentage)
print(richness5)
print(omg)
print(omg_percentage)
print(OMG)
print(OMG_percentage)
print(lol)
print(lol_percentage)
                                                                        #ερώτηση 1β
Python=text6.count("Python")                                            #συχνότητα εμφάνισης λέξης "Python"
Python_percentage=100*text6.count("Python")/len(text6)                  #ποσοστό συχνότητας εμφάνισης λέξης "Python" επί του λεξιλογίου
Grail=text6.count("Grail")                                              #συχνότητα εμφάνισης λέξης "Grail"
Grail_percentage=100*text6.count("Grail")/len(text6)                    #ποσοστό συχνότητας εμφάνισης λέξης "Grail" επί του λεξιλογίου
sacred=text6.count("sacred")                                            #συχνότητα εμφάνισης λέξης "sacred"
sacred_percentage=100*text6.count("sacred")/len(text6)                  #ποσοστό συχνότητας εμφάνισης λέξης "sacred" επί του λεξιλογίου
message=text5.count("message")                                          #συχνότητα εμφάνισης λέξης "message"
message_percentage=100*text5.count("message")/len(text5)                #ποσοστό συχνότητας εμφάνισης λέξης "message" επί του λεξιλογίου
read=text5.count("read")                                                #συχνότητα εμφάνισης λέξης "read"
read_percentage=100*text5.count("read")/len(text5)                      #ποσοστό συχνότητας εμφάνισης λέξης "read" επί του λεξιλογίου
king=text5.count("king")                                                #συχνότητα εμφάνισης λέξης "king"
king_percentage=100*text5.count("king")/len(text5)                      #ποσοστό συχνότητας εμφάνισης λέξης "king" επί του λεξιλογίου
print(Python)
print(Python_percentage)
print(Grail)
print(Grail_percentage)
print(sacred)
print(sacred_percentage)
print(message)
print(message_percentage)
print(read)
print(read_percentage)
print(king)
print(king_percentage)

print(sent1)                                                            #B
fdist1=FreqDist(text1)
print(fdist1)
print(fdist1.most_common(50))
print(fdist1.plot(50))

fdist6=FreqDist(text6)                                                  #C Βάζει στην μεταβλητή fdist6 την κατανομή συχνότητας του text6
print(fdist6)
print(fdist6.most_common(50))                                           #Εμφανίζει τα 50 συχνότερα στοιχεία
print(fdist6.plot(50))                                                  #Κάνει την γραφική συχνοτήτων

print(sent1)                                                            #Εμφανίζει την λίστα της πρώτης πρότασης του κειμένου 1
tokens1=sent1
normalized_sent1=[x.lower() for x in tokens1]                           #Ερώτηση 4 Κανονικοποίηση. Μετατρέπει τα κεφαλαία σε μικρά
print(normalized_sent1)

tokens2=text2[:200]                                                     #Κανονικοποίηση stemming 200 πρώτων λέξεων του κειμένου 2. Κόβει τις καταλήξεις
porter=nltk.PorterStemmer()
print([porter.stem(t) for t in tokens2])

wnl=nltk.WordNetLemmatizer()                                            #Κανονικοποίηση lemming 200 πρώτων λέξεων του κειμένου 2. Ταιριάζει τις λέξεις με κοινό νόημα
print([wnl.lemmatize(t) for t in tokens2])

sentence="Δύο με έξι παίκτες κλειδώνονται σε ένα δωμάτιο. Μοναδική αποστολή τους να δραπετεύσουν από τον μυστηριώδη χώρο εκμεταλλευόμενοι όλα τα κρυμμένα στοιχεία που βρίσκονται διάσπαρτα. Αινίγματα, γρίφοι, κλειδιά, μυστικές πόρτες και καταπακτές και ένα χρονόμετρο που μετράει αντίστροφα, είναι ο νέος τρόπος διασκέδασης που ψηφίζουν τουρίστες και Αθηναίοι."      #Ερώτηση 5
token10=sentence
normalized_sentence=[x.lower() for x in token10]                        #Κανονικοποίηση κεφαλαίων σε δική μου πρόταση στα Ελληνικά
print(normalized_sentence)                                              #Βλέπουμε πως οι λεκτικές μονάδες είναι ένα γράμμα. Πρέπει πρώτα να κάνουμε tokenization
sentence_eng="An escape room, also known as an escape game, puzzle room or exit game, is a game in which a team of players discover clues, solve puzzles, and accomplish tasks in one or more rooms in order to accomplish a specific goal in a limited amount of time.[1][2] The goal is often to escape from the site of the game."
token10eng=sentence_eng
normalized_sentence_eng=[x.lower() for x in token10eng]                 #Κανονικοποίηση κεφαλαίων σε δική μου πρόταση στα Αγγλικά
print(normalized_sentence_eng)                                          #Βλέπουμε πως οι λεκτικές μονάδες είναι ένα γράμμα. Πρέπει πρώτα να κάνουμε tokenization
print(sentence.split())                                                 #Απλό tokenization που δεν χωρίζει τα σημεία στίξης από τις λέξεις
sent10=sentence.split()
token10=sent10
normalized_sent10=[x.lower() for x in token10]                          #Κανονικοποίηση κεφαλαίων σε δική μου πρόταση tokenized στα Ελληνικά
print(normalized_sent10)
print(sentence_eng.split())
sent10_eng=sentence_eng.split()
token10eng=sent10_eng
normalized_sent10_eng=[x.lower() for x in token10eng]                   #Κανονικοποίηση κεφαλαίων σε δική μου πρόταση tokenized στα Αγγλικά
print(normalized_sent10_eng)
porter10=nltk.PorterStemmer()
print([porter10.stem(t) for t in token10])                              #Κανονικοποίηση καταλήξεων σε δική μου πρόταση tokenized στα Ελληνικά
porter10eng=nltk.PorterStemmer()
print([porter10eng.stem(t) for t in token10eng])                        #Κανονικοποίηση καταλήξεων σε δική μου πρόταση tokenized στα Αγγλικά
wnl10=nltk.WordNetLemmatizer()
print([wnl10.lemmatize(t) for t in token10])                            #Κανονικοποίηση κοινού νοήματος σε δική μου πρόταση tokenized στα Ελληνικά
wnl10eng=nltk.WordNetLemmatizer()
print([wnl10eng.lemmatize(t) for t in token10eng])                      #Κανονικοποίηση κοινού νοήματος σε δική μου πρόταση tokenized στα Αγγλικά

sentenceex="Monticello wasn't designated as UNESCO World Heritage Site until 1987."     #Ερώτηση 6 Tokenization
print(sentenceex.split())                                                               #Tokenization παραδείγματος με split
print(nltk.word_tokenize(sentenceex))                                                   #Tokenization παραδείγματος με το nltk
print(sentence.split())                                                                 #Tokenization δικής μου πρότασης στα Ελληνικά με split
tokens10=nltk.word_tokenize(sentence)                                                   #Tokenization δικής μου πρότασης στα Ελληνικά με το nltk
print(tokens10)
print(sentence_eng.split())                                                             #Tokenization δικής μου πρότασης στα Αγγλικά με split
tokens10eng=nltk.word_tokenize(sentence_eng)                                            #Tokenization δικής μου πρότασης στα Αγγλικά με το nltk
print(tokens10eng)
sent2=' '.join(text2[:200])                                                             #Κάνει τις 200 πρώτες λέξεις της λίστας text2 string για να μπορέσουν να γίνουν tokenized
print(sent2)                                                                            #Εμφανίζει το string
print(sent2.split())                                                                    #Η λίστα που έγινε με split()
print(nltk.word_tokenize(sent2))                                                        #Η λίστα που έγινε με το nltk

print(string.punctuation)                                               #Εμφάνιση σημείων στίξης
nltk.download('stopwords')
stopwords = nltk.corpus.stopwords.words('english')
print(stopwords)                                                        #Εμφάνιση Αγγλικών προθημάτων
print(len(stopwords))                                                   #Ερώτηση 7 πλήθος Αγγλικών προθημάτων
stopwords_greek=nltk.corpus.stopwords.words('greek')
print(stopwords_greek)                                                  #Εμφάνιση Ελληνικών προθημάτων
print(len(stopwords_greek))                                             #Ερώτηση 7 πλήθος Ελληνικών προθημάτων

def clean(tokens2):                                                     #Ερώτηση 8 συνάρτηση που καθαρίζει ένα κείμενο από προθήματα και σημεία στίξης
    cleaned_tokens=[]
    for token in tokens2:
        if token not in string.punctuation and token not in stopwords and token not in stopwords_greek:
            cleaned_tokens.append(token)                                #Βάζει στη νέα καθαρή λίστα στο τέλος τις λεκτικές μονάδες που ΔΕΝ είναι σημεία στίξης ή προθήματα
    return cleaned_tokens
                       
normalized_tokens2=[x.lower() for x in tokens2]                         #Κανονικοποίηση των πρώτων 200 λέξεων του κειμένου 2
print(clean(normalized_tokens2))                                        #Καλείται η συνάρτηση καθαρισμού                            
normalized_tokens10eng=[x.lower() for x in tokens10eng]
print(clean(normalized_tokens10eng))
normalized_tokens10=[x.lower() for x in tokens10]
print(clean(normalized_tokens10))

fdist2=FreqDist(tokens2)                                                #Βάζει στην μεταβλητή fdist2 την κατανομή συχνότητας των 200 πρώτων λέξεων του text2
print(fdist2)
print(fdist2.most_common(50))                                           #Εμφανίζει τα 50 συχνότερα στοιχεία
print(fdist2.plot(50))                                                  #Κάνει την γραφική συχνοτήτων
fdist2cleaned=FreqDist(clean(normalized_tokens2))                       #Βάζει στην μεταβλητή fdist2cleaned την κατανομή συχνότητας των 200 πρώτων λέξεων του text2 αφού πρώτα καλέσει την συνάρτηση clean για να καθαρίσει το κείμενο από τα σημεία στίξης και τα προθήματα
print(fdist2cleaned)
print(fdist2cleaned.most_common(50))                                    #Εμφανίζει τα 50 συχνότερα στοιχεία του καθαρού κειμένου
print(fdist2cleaned.plot())                                             #Κάνει την γραφική συχνοτήτων του καθαρού κειμένου