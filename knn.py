from main import load_data

class KNN:

    def __init__(self, k=3):
        self.k = k
        self.X_train = None
        self.y_train = None

    def fit(self, X_train, y_train):
        self.X_train = X_train
        self.y_train = y_train

    def _distance(self, point1, point2):
        somme = 0
        for i in range(len(point1)):
         somme =somme + (point1[i]-point2[i])**2
        return somme ** 0.5
    

    def predict(self, X_test):
        predictions = []
        for x in X_test:
            distances=[]
            for i in range (len(self.X_train)):
                d= self._distance (x,self.X_train[i])
                distances.append((d, self .y_train[i]))
            distances.sort(key=lambda t: t[0])
            k_voisins = distances[:self.k]
            compteur = {}
            for _, label in k_voisins:
                if label not in compteur:
                    compteur[label] = 0
                compteur[label] = compteur[label] + 1
            meilleur_label = max(compteur, key=lambda k: compteur[k])
            predictions.append(meilleur_label)
        return predictions
            


    def evaluate (self,X_test, y_test):
        predictions = self . predict(X_test)
        nb_correct=0
        for i in range (len(y_test)):
            if predictions[i] == y_test[i]:
               nb_correct = nb_correct + 1
        return nb_correct/ len (y_test)     


    def grid_search(self, X_train, y_train, X_val, y_val, liste_k):
        meilleur_k = None
        meilleure_acc = 0
        for k_candidat in liste_k:
            self.k = k_candidat
            self.fit(X_train, y_train)
            acc = self.evaluate(X_val, y_val)
            if acc > meilleure_acc:
                meilleure_acc = acc
                meilleur_k = k_candidat
        return meilleur_k     
