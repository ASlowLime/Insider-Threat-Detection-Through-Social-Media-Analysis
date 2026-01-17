The system is run through the main.py file found in the main folder.


VI. User Guide
This system is relatively straightforward to use; however, some setup is required in order for the system to be run.
Initial Setup
As two APIs are used in this system, the system user will have to generate their own keys for the Mistral and Bluesky APIs.
Mistral API Key
In order to generate a Mistral API key, the system user will need to create an account with Mistral on their website, ensuring that they enter their card details. No charges will be placed on the system user’s card, as we only use the free tier of the API. They can then go to the following website: https://console.mistral.ai/home. From here, they will need to navigate to the “API Keys” tab and click on the “Create new key” button. They must then copy the generated key and paste it into the MistralAPIKey.txt file within the provided system files.
Bluesky API Details
The atproto module that interacts with Bluesky does not use a traditional API key, instead using the user’s Bluesky login information. In order for the Bluesky post retrievals to work, the system user must open the BlueSkyAPIDetails.txt file and post their Bluesky handle on line one, followed by their password on line two.
Requirements
This system was created and tested using Python 3.9.7. As such, it can only be guaranteed to work properly on this version, however most Python versions newer than Python 3.8 should not have issues running this system.
Modules that are not found in a standard Python library are also used and need to be installed through PIP. The following modules need to be installed: atproto, mistralai, and PyQt5. If the system user wants to create their own models, then they need the following modules: NumPy and sklearn.
System Use
The main system has an intuitive GUI which is designed to be simple for any user to interact with. A Bluesky handle can be entered into the text field at the top of the GUI, and settings can be configured in the box beneath it. These settings include the number of repetitions that are performed during analysis, the choice to include likes and tertiary content, and which machine learning model to be used. It is recommended to use either the Linear SVC Model, the Polynomial SVC Model, or the Logistic Regression Model. The Polynomial model tends to be better at only identifying malicious insider threats, while the Logistic Regression Model and the Linear SVC Model can also identify potential whistleblowers.
Model Training
The system also comes with the utilities needed in order for users to retrain their own models based on their own training data. In order to do this, they need at least two text files: TwitterTargets.txt and BlueskyTargets.txt. TwitterTargets.txt will contain the names of any text files containing posts from X, and an indication of if they are an insider threat or not. For example, for the file InsiderThreat.txt, the line in TwitterTargets.txt will look like the following: InsiderThreat, 1. A one is used as this is an example of an insider threat. BlueskyTargets.txt will contain a Bluesky handle and an insider threat indicator in the same vein as TwitterTargets.txt.

The MistralAPIKey.txt file and BlueSkyAPIDetails.txt file need to be updated with log in details and API keys.
