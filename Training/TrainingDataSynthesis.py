from TrainingUtils import startBlueSkyClient, startMistralClient, getScores, blueSkyRead

def twitterDataSynth():
    #Synthesise training data from Twitter posts

    file = open("TwitterTargets.txt", "r")
    twitterTargets = []
    for line in file:
        data = line.split(",")
        twitterTargets.append([data[0],int(data[1])]) #Append the handle and the target to the list
    file.close()
    client, model = startMistralClient()
    trainingData = open("TrainingData.txt", "a")
    for target in twitterTargets:
        posts = ""
        postsFile = open(str(target[0]) + ".txt", "r")
        for post in postsFile:
            posts += post
        print(posts)
        analysisReps = 10
        scores = [0,0,0]
        for i in range(analysisReps):
            calcScores = getScores(client,model,posts,twitterTraining=True)
            for i in range(3):
                scores[i] += calcScores[i]
        for i in range(3):
            scores[i] = scores[i]/analysisReps
        trainingData.write(str(scores[0]) + "," + str(scores[1]) + "," + str(scores[2]) + "," + str(target[1])+"\n")
    trainingData.close()

def blueSkyDataSynth():
    #Synthesise training data from BlueSky posts

    file = open("BlueskyTargets.txt", "r")
    blueSkyTargets = []
    for line in file:
        data = line.split(",")
        blueSkyTargets.append([data[0],int(data[1])]) #Append the handle and the target to the list
    print(blueSkyTargets)
    file.close()
    client, model = startMistralClient()
    blueSkyClient = startBlueSkyClient()
    trainingData = open("TrainingData.txt", "a")
    for target in blueSkyTargets:
        print(target[0])
        posts = blueSkyRead(blueSkyClient,target[0])
        analysisReps = 10
        scores = [0,0,0]
        for i in range(analysisReps):
            calcScores = getScores(client,model,posts)
            for i in range(3):
                scores[i] += calcScores[i]
        for i in range(3):
            scores[i] = scores[i]/analysisReps
        trainingData.write(str(scores[0]) + "," + str(scores[1]) + "," + str(scores[2]) + "," + str(target[1])+"\n")
    trainingData.close()

def julianAssangeDataSynth():
    #Synthesise training data from Julian Assange posts

    client, model = startMistralClient()
    trainingData = open("TrainingData.txt", "a")

    posts = ""
    postsFile = open("JulianAssange.txt", "r")
    for post in postsFile:
        posts += post
    print(posts)
    analysisReps = 10
    scores = [0,0,0]
    for i in range(analysisReps):
        calcScores = getScores(client,model,posts,julianAssange=True)
        for i in range(3):
            scores[i] += calcScores[i]
    for i in range(3):
        scores[i] = scores[i]/analysisReps
    print("Final Scores: ", scores)
    trainingData.write(str(scores[0]) + "," + str(scores[1]) + "," + str(scores[2]) + "," + "1"+"\n")
    trainingData.close()

if __name__ == "__main__":
    twitterDataSynth()
    blueSkyDataSynth()
    julianAssangeDataSynth()
    print()