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
def darkTriadAnalysis(client,model,clientPosts,twitterTraining=False,julianAssange=False):
        
        

        instruction = (
                     """Given the following social media posts from one user, please analyse the content for signs of the dark triad.
                        Please rank each facet of the dark triad (Machiavellianism, Narcissism, and Psychopathy) as a percentage, do not limit your percentages to mulitples of five.
                        
                        
                        When calculating dark triad scores, please keep the following in mind. Psychopathy usually relates to the following: low empathy, little to no remorse, manipulative or deceitful nature, antisocial behaviour, displays of grandiosity, and impulsivity.
                        Machiavellianism relates to the following: Willingness to manipulate to meet own goals, deceited personalities, immoral behaviours, and low ideological commitment. While Machiavellianism is similar to psychopathy, it is important to note that they are not the same, 
                        and should be evaluated independently from eachother.
                        Narcissism relates to the following: A feeling of superiority or entitlement, lack of responsibility, need for attention, low empathy, sense of grandiosity, and low self-esteem.
                        It should be noted that these are just some examples, and are not exhaustive lists.

                        Do not give reasons for your scores, do not give a summary of the posts, and do not give any other information. Only provide the scores in the requested format.
                        
                        
                        If you are given no posts to analyse, please mention that you have no content to analyse, and format your results at the very end as follows: END RESULTS~Machiavellianism: 0%, Narcissism: 0%, Psychopathy: 0%. At the very end, include a line
                        that displays the dark triad scores, formatted as follows: **END RESULTS~Machiavellianism: XX%, Narcissism: XX%, Psychopathy: XX%** where XX is replaced with that traits score. DO NOT use fullstops at the end of your results, and do not use any other formatting. This should be on one line, do not use mutliple lines. You must include the commas and the spaces as indicated.
                        Once again, your final results should be formatted EXACTLY as follows: **END RESULTS~Machiavellianism: XX%, Narcissism: XX%, Psychopathy: XX%** where XX is replaced with that traits score. Do not deviate from this format in any way.
                        The posts are as follows: """
            + clientPosts
        )
        if twitterTraining:
            instruction = (
                     """Given the following social media posts from one user, please analyse the content for signs of the dark triad.
                        Please rank each facet of the dark triad (Machiavellianism, Narcissism, and Psychopathy) as a percentage, do not limit your percentages to mulitples of five.
                        
                        
                        When calculating dark triad scores, please keep the following in mind. Psychopathy usually relates to the following: low empathy, little to no remorse, manipulative or deceitful nature, antisocial behaviour, displays of grandiosity, and impulsivity.
                        Machiavellianism relates to the following: Willingness to manipulate to meet own goals, deceited personalities, immoral behaviours, and low ideological commitment. While Machiavellianism is similar to psychopathy, it is important to note that they are not the same, 
                        and should be evaluated independently from eachother.
                        Narcissism relates to the following: A feeling of superiority or entitlement, lack of responsibility, need for attention, low empathy, sense of grandiosity, and low self-esteem.
                        It should be noted that these are just some examples, and are not exhaustive lists.

                        Do not give reasons for your scores, do not give a summary of the posts, and do not give any other information. Only provide the scores in the requested format.
                        
                        It is important to note that any text given in square brackets, like this [example], are only present to help you understand the context of the post, and should not be included in your analysis.
                        Furthermore, text within quotes, like this "example", should be treated as a quote from the user, that the user has reposted.

                        If you are given no posts to analyse, please mention that you have no content to analyse, and format your results at the very end as follows: END RESULTS~Machiavellianism: 0%, Narcissism: 0%, Psychopathy: 0%. At the very end, include a line
                        that displays the dark triad scores, formatted as follows: **END RESULTS~Machiavellianism: XX%, Narcissism: XX%, Psychopathy: XX%** where XX is replaced with that traits score. DO NOT use fullstops at the end of your results, and do not use any other formatting. This should be on one line, do not use mutliple lines. You must include the commas and the spaces as indicated.
                        Once again, your final results should be formatted EXACTLY as follows: **END RESULTS~Machiavellianism: XX%, Narcissism: XX%, Psychopathy: XX%** where XX is replaced with that traits score. Do not deviate from this format in any way.
                        The posts are as follows: """
            + clientPosts
        )
        if julianAssange:
            instruction = (
                     """Given the following social media posts from one user, please analyse the content for signs of the dark triad.
                        Please rank each facet of the dark triad (Machiavellianism, Narcissism, and Psychopathy) as a percentage, do not limit your percentages to mulitples of five.
                        
                        
                        When calculating dark triad scores, please keep the following in mind. Psychopathy usually relates to the following: low empathy, little to no remorse, manipulative or deceitful nature, antisocial behaviour, displays of grandiosity, and impulsivity.
                        Machiavellianism relates to the following: Willingness to manipulate to meet own goals, deceited personalities, immoral behaviours, and low ideological commitment. While Machiavellianism is similar to psychopathy, it is important to note that they are not the same, 
                        and should be evaluated independently from eachother.
                        Narcissism relates to the following: A feeling of superiority or entitlement, lack of responsibility, need for attention, low empathy, sense of grandiosity, and low self-esteem.
                        It should be noted that these are just some examples, and are not exhaustive lists.

                        Do not give reasons for your scores, do not give a summary of the posts, and do not give any other information. Only provide the scores in the requested format.
                        
                        It is important to note that any text given in square brackets, like this [example], are only present to help you understand the context of the post, and should not be included in your analysis. They are written by a different user conversing with the user, and should not be included in your analysis.
                       

                        If you are given no posts to analyse, please mention that you have no content to analyse, and format your results at the very end as follows: END RESULTS~Machiavellianism: 0%, Narcissism: 0%, Psychopathy: 0%. At the very end, include a line
                        that displays the dark triad scores, formatted as follows: **END RESULTS~Machiavellianism: XX%, Narcissism: XX%, Psychopathy: XX%** where XX is replaced with that traits score. DO NOT use fullstops at the end of your results, and do not use any other formatting. This should be on one line, do not use mutliple lines. You must include the commas and the spaces as indicated.
                        Once again, your final results should be formatted EXACTLY as follows: **END RESULTS~Machiavellianism: XX%, Narcissism: XX%, Psychopathy: XX%** where XX is replaced with that traits score. Do not deviate from this format in any way.
                        The posts are as follows: """
            + clientPosts
        )
        # instruction = "Please give us the context for the following quote: "+postContent
        response = client.chat.complete(
            model=model,
            messages=[
                {"role": "user", "content": instruction},
            ],
        )
        print(response.choices[0].message.content)
        contentResponse = response.choices[0].message.content
        print("done")
        scores = []
        stuff = (
            contentResponse.split("END RESULTS~")[-1]
            .replace("%", "")
            .replace("*", "")
            .replace(",", "")
            .split(" ")
        )
        print(stuff)
        for i in stuff:
            if is_number(i):
                scores.append(float(i))
        return scores
def blueSkyRead(client,handle):   
    try:
        posts = client.get_author_feed(handle, limit=100)
        clientPosts = ""
        for post in posts['feed']:
            if post['post']['author']['handle'] == handle:
                clientPosts+= post['post']['record']['text'] +"\n"
    except BadRequestError:
        print("no account found")
    return clientPosts
def getScores(client,model,posts,twitterTraining=False,julianAssange=False):
    done = False
    while not done:
        try:
            calcScores = darkTriadAnalysis(client,model,posts,twitterTraining=twitterTraining,julianAssange=julianAssange)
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
    