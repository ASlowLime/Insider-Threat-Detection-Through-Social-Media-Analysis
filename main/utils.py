from atproto import Client
from atproto_client.exceptions import BadRequestError


import mistralai as m
import time
def is_number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False

def startMistralClient():
    '''Starts the Mistral client and returns it using the API key stored in the MistralAPIKey.txt file'''
    file = open("../MistralAPIKey.txt","r")
    apiKey = file.readline()
    file.close()
    model = "mistral-large-latest"
    client = m.Mistral(api_key=apiKey)
    return client, model
def startBlueSkyClient():
    '''Starts the BlueSky client and logs in using the credentials stored in the BlueSkyAPIDetails.txt file'''
    file = open("../BlueSkyAPIDetails.txt","r")
    username = file.readline().replace("\n","")
    password = file.readline().replace("\n","")
    file.close()
    client = Client()
    client.login(username,password)
    return client
def darkTriadAnalysis(client,model,clientPosts):        

        instruction = (
                     """Given the following social media posts from one user, please analyse the content for signs of the dark triad.
                        Please rank each facet of the dark triad (Machiavellianism, Narcissism, and Psychopathy) as a percentage, do not limit your percentages to multiples of five.
                        
                        
                        When calculating dark triad scores, please keep the following in mind. Psychopathy usually relates to the following: low empathy, little to no remorse, manipulative or deceitful nature, antisocial behaviour, displays of grandiosity, and impulsivity.
                        Machiavellianism relates to the following: Willingness to manipulate to meet own goals, deceited personalities, immoral behaviours, and low ideological commitment. While Machiavellianism is similar to psychopathy, it is important to note that they are not the same, 
                        and should be evaluated independently from each other.
                        Narcissism relates to the following: A feeling of superiority or entitlement, lack of responsibility, need for attention, low empathy, sense of grandiosity, and low self-esteem.
                        It should be noted that these are just some examples, and are not exhaustive lists.

                        Do not give reasons for your scores, do not give a summary of the posts, and do not give any other information. Only provide the scores in the requested format.
                        
                        
                        If you are given no posts to analyse, please mention that you have no content to analyse, and format your results at the very end as follows: END RESULTS~Machiavellianism: 0%, Narcissism: 0%, Psychopathy: 0%. At the very end, include a line
                        that displays the dark triad scores, formatted as follows: **END RESULTS~Machiavellianism: XX%, Narcissism: XX%, Psychopathy: XX%** where XX is replaced with that traits score. DO NOT use full stops at the end of your results, and do not use any other formatting. This should be on one line, do not use multiple lines. You must include the commas and the spaces as indicated.
                        Once again, your final results should be formatted EXACTLY as follows: **END RESULTS~Machiavellianism: XX%, Narcissism: XX%, Psychopathy: XX%** where XX is replaced with that traits score. Do not deviate from this format in any way.
                        The posts are as follows: """
            + clientPosts
        )
        
        response = client.chat.complete(
            model=model,
            messages=[
                {"role": "user", "content": instruction},
            ],
        )
        contentResponse = response.choices[0].message.content
        scores = []
        output = (
            contentResponse.split("END RESULTS~")[-1] #Get last line, will contain the scores
            .replace("%", "")
            .replace("*", "")
            .replace(",", "")
            .split(" ") #Split by spaces    
        )
        for i in output:
            if is_number(i):
                scores.append(float(i))
        return scores
def blueSkyRead(client,handle,includeLikes=False): 
    '''Reads the 100 most recent posts from the BlueSky account and returns them as a string'''  
    try:
        displayName = ""
        posts = client.get_author_feed(handle, limit=100) #Get the 100 most recent posts
        clientPosts = ""
        for post in posts['feed']: 
            if post['post']['author']['handle'] == handle: #Check if the post is from the user, then add it to the string
                displayName = post['post']['author']['display_name'] #Get the user's display name, if it exists
                clientPosts+= post['post']['record']['text'] +"\n"
            elif includeLikes: #If the post is not from the user, check if we include likes, then add it to the string
                clientPosts+= post['post']['record']['text'] +"\n"
    except BadRequestError:
        raise BadRequestError("Bad request, please check the handle and try again.")
    if displayName == "": #If the display name is empty, set it to the handle
        displayName = handle
    return clientPosts, displayName
def getScores(client,model,posts):
    '''Calls the darkTriadAnalysis function and handles the API errors'''
    done = False
    while not done:
        try:
            calcScores = darkTriadAnalysis(client,model,posts)
            done = True
        except m.SDKError as e:
            print(e)
            print("Mistral API is not responding, trying again in 3 seconds.")
            time.sleep(3)
    return calcScores

if __name__ == "__main__":
    # blueSkyRead()
    mistralClient, mistralModel = startMistralClient()
    blueskyClient = startBlueSkyClient()
    handle = "esnowden.bsky.social"
    scores = [0,0,0]
    numOfReps = 10
    for i in range(numOfReps):
    
        posts = blueSkyRead(blueskyClient,handle)
        calcScores = getScores(mistralClient,mistralModel,posts)

        for i in range(3):
            scores[i] += calcScores[i]
        time.sleep(3)
    for i in range(3):
        scores[i] = scores[i]/numOfReps
    print(scores)
    