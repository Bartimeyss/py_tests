def bruteForce(words):
    maxLen = 0
    wordPair = ("", "")
    suf = ""

    for i in range(len(words)):
        for j in range(i + 1, len(words)):
            for k in range(min(len(words[i]), len(words[j])), maxLen, -1):
                if words[i][-k:] == words[j][:k]:
                    if k > maxLen:
                        maxLen = k
                        wordPair = (words[i], words[j])
                        suf = words[i][-k:]
                        break
    print(maxLen, *wordPair, suf)


def dictFind(words):
    sufDict = {}
    prefDict = {}
    maxLen = 0
    wordPair = ("", "")
    suf = ""

    for word in words:
        length = len(word)
        for k in range(1, length):
            sufStr = word[-k:]
            prefStr = word[:k]
            if sufStr not in sufDict:
                sufDict[sufStr] = set()
            sufDict[sufStr].add(word)
            if prefStr not in prefDict:
                prefDict[prefStr] = set()
            prefDict[prefStr].add(word)

    for i in range(len(words)):
        for j in range(len(words)):
            if i == j:
                continue
            w1 = words[i]
            w2 = words[j]
            maxK = min(len(w1), len(w2))
            for k in range(maxK, maxLen, -1):
                if w1[-k:] == w2[:k]:
                    if k > maxLen:
                        maxLen = k
                        wordPair = (w1, w2)
                        suf = w1[-k:]
                    break

    print(maxLen, *wordPair, suf)

#bruteForce()
#fast()