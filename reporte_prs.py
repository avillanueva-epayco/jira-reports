import requests
import json
import base64
import csv
import os
from dotenv import load_dotenv

load_dotenv()

# ==========================================
# 1. CONFIGURATION
# ==========================================
JIRA_DOMAIN = os.getenv("JIRA_DOMAIN")
EMAIL = os.getenv("JIRA_EMAIL")
API_TOKEN = os.getenv("JIRA_API_TOKEN")

if not all([JIRA_DOMAIN, EMAIL, API_TOKEN]):
    print("Error: Faltan credenciales. Asegúrate de tener configurado el archivo .env")
    exit()

JQL_QUERY = 'project = "BP" AND sprint in openSprints() AND development[pullrequests].all > 0 AND status = "Preparación Release"'

# ==========================================
# 2. AUTHENTICATION PREPARATION
# ==========================================
credentials = f"{EMAIL}:{API_TOKEN}"
credentialsB64 = base64.b64encode(credentials.encode('utf-8')).decode('utf-8')

headers = {
    "Authorization": f"Basic {credentialsB64}",
    "Accept": "application/json"
}

def getSprintCards():
    print(f"Searching for cards with JQL...\n")
    searchUrl = f"https://{JIRA_DOMAIN}.atlassian.net/rest/api/3/search/jql"
    
    params = {
        "jql": JQL_QUERY,
        "maxResults": 100, 
        "fields": "summary,assignee" 
    }
    
    response = requests.get(searchUrl, headers=headers, params=params)
    
    if response.status_code != 200:
        print(f"Error in JQL search: {response.status_code} - {response.text}")
        return []
        
    data = response.json()
    issues = data.get("issues", [])
    
    cards = []
    for issue in issues:
        assigneeData = issue.get("fields", {}).get("assignee")
        assigneeName = assigneeData.get("displayName", "Unassigned") if assigneeData else "Unassigned"
        
        cards.append({
            "id": issue["id"], 
            "key": issue["key"],
            "assignee": assigneeName # We store the name here
        })
        
    print(f"Found {len(cards)} cards to process!\n")
    return cards

def getPrsForCard(card):
    issueId = card["id"]   
    issueKey = card["key"] 
    assignee = card["assignee"]

    devUrl = f"https://{JIRA_DOMAIN}.atlassian.net/rest/dev-status/1.0/issue/detail"
    
    params = {
        "issueId": issueId,
        "applicationType": "GitHub", 
        "dataType": "pullrequest"
    }
    
    response = requests.get(devUrl, headers=headers, params=params)
    
    if response.status_code != 200:
        print(f"Error obtaining PRs for {issueKey}: {response.status_code}")
        return []
        
    data = response.json()
    foundPrs = []
    
    details = data.get("detail", [])
    if details:
        prList = details[0].get("pullRequests", [])
        for pr in prList:
            repoName = pr.get("source", {}).get("repository", {}).get("name", "Unknown")
            foundPrs.append({
                "card": issueKey, 
                "assignee": assignee, # Update: Added to the final PR data
                "repository": repoName,
                "prStatus": pr.get("status", "Unknown"),
                "prName": pr.get("name", "No Name"),
                "prUrl": pr.get("url", "No URL")
            })
            
    return foundPrs

def generateReport():
    cards = getSprintCards()
    
    if not cards:
        print("No cards found or there was a connection error.")
        return

    allPrs = []
    
    for card in cards:
        print(f"Fetching PRs for {card['key']} ({card['assignee']})...")
        prsForThisCard = getPrsForCard(card)
        allPrs.extend(prsForThisCard)
        
    filename = "pull_requests_report.csv"
    print(f"\nGenerating file {filename}...")
    
    if allPrs:
        columns = ["card", "assignee", "repository", "prStatus", "prName", "prUrl"]
        
        with open(filename, mode='w', newline='', encoding='utf-8') as csvFile:
            writer = csv.DictWriter(csvFile, fieldnames=columns)
            writer.writeheader()
            for pr in allPrs:
                writer.writerow(pr)
        print(f"Process completed successfully! Check the file {filename}")
    else:
        print("The process finished, but no valid Pull Requests were found in the cards.")

if __name__ == "__main__":
    generateReport()