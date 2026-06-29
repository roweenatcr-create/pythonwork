class Anagram:

    def solution(self,word_1,word_2):
        print(sorted(word_1)==sorted(word_2))
ang = Anagram()
ang.solution("listen","silent")
ang.solution("hen","chicken")