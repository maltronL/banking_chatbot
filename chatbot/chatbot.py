from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import random



#Implements the chatbot logic using skilearn
class BankingChatbot:
    def __init__(self, data):
        self.data = data
        self.vectorizer = TfidfVectorizer()
        
        # Add error checking for data loaded for training
        required_keys = {'tag', 'pattern', 'response'}
        if not all(required_keys.issubset(item.keys()) for item in self.data):
            raise ValueError("Each item in data must contain 'tag', 'pattern', and 'response' keys")
        
        self.patterns = [item['pattern'] for item in self.data]
        self.tfidf_matrix = self.vectorizer.fit_transform(self.patterns)

    def get_response(self, user_input): 
        user_vector = self.vectorizer.transform([user_input])
        similarities = cosine_similarity(user_vector, self.tfidf_matrix)[0] #matches answers for similarities
        
        # Get top 3 matches for an answer, and then check if the answers are relevant to the question.
        #Each answer will be given a score
        top_matches = sorted(enumerate(similarities), key=lambda x: x[1], reverse=True)[:3]
        
        for index, similarity in top_matches:
            if similarity > 0.3:  # Threshold for similarity
                matched_tag = self.data[index]['tag']
                
                # Check if the tag is relevant to banking
                if self.is_relevant_tag(matched_tag):
                    return self.data[index]['response']
        
        return "I'm sorry, I can only assist with banking-related queries. Could you please ask a question about our banking services?"

    def is_relevant_tag(self, tag):
        # Define tags that are relevant to Banking services
        relevant_tags = {'greeting', 'account', 'transfer', 'balance', 'loan', 'card', 'investment'}
        return tag in relevant_tags

    def greet(self): #This is the function for greeting tag, will seperate all categories of issues the chatbot will deal with into seperate files
        return random.choice([item['response'] for item in self.data if item['tag'] == 'greeting'])