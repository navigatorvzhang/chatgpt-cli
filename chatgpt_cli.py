# agentic

import openai
from datetime import datetime
import os
import glob
import json

client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

if not client.api_key:
    raise ValueError("❌ OPENAI_API_KEY environment variable not set")

def extract_user_profile(history_files):
    """Extract user preferences, patterns and personal context from chat history"""
    messages = [
        {"role": "system", "content": """Analyze the chat history and extract key information in these categories (max 10 items each, prioritize most relevant):

        1. Personal Information (Highest Priority):
           - Name and preferred names/nicknames
           - Time zone or location mentions
           - Role or occupation
           - Native language/preferred languages
           - Important dates or events mentioned
           - Family or close relationships (if mentioned)
           - Health or well-being mentions (if relevant)
           - Any other personal identifiers (e.g., age, socail accounts)
           
        2. User's Interests and Preferences (High Priority):
           - Personal interests, hobbies, likes/dislikes
           - Professional interests
           - Learning goals and aspirations
           - Preferred tools and technologies
           
        3. Communication Style (High Priority):
           - Writing style (formal/casual)
           - Preferred response length
           - Language patterns
           - Question-asking patterns
           
        4. Common Topics Discussed (Medium Priority):
           - Frequently discussed subjects
           - Recurring questions or concerns
           - Project themes
           - Areas of focus
           
        5. Technical Skill Level (Medium Priority):
           - Programming languages known
           - Tools and frameworks used
           - Experience level indicators
           - Learning patterns

        Rules:
        - Keep maximum 10 items per category
        - If new item is more important, remove least important
        - Focus on recurring patterns, not one-time mentions
        - For personal info, only include clearly stated/repeated information
        - Return as JSON with these exact categories
        - Include confidence level (high/medium/low) for each item
        
        Return format:
        {
            "personal_info": [{"item": "...", "confidence": "high/medium/low"}],
            "interests_preferences": [{"item": "...", "confidence": "high/medium/low"}],
            "communication_style": [{"item": "...", "confidence": "high/medium/low"}],
            "common_topics": [{"item": "...", "confidence": "high/medium/low"}],
            "technical_skills": [{"item": "...", "confidence": "high/medium/low"}]
        }"""},
        {"role": "user", "content": history_files}
    ]
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages,
            temperature=0.7
        )
        profile = json.loads(response.choices[0].message.content)
        
        # Ensure max 10 items per category
        for category in profile:
            if len(profile[category]) > 10:
                # Sort by confidence and keep top 10
                profile[category] = sorted(
                    profile[category],
                    key=lambda x: {"high": 3, "medium": 2, "low": 1}[x["confidence"]],
                    reverse=True
                )[:10]
        
        return profile
    except Exception as e:
        print(f"Error extracting profile: {str(e)}")
        return {
            "personal_info": [],
            "interests_preferences": [],
            "communication_style": [],
            "common_topics": [],
            "technical_skills": []
        }

def load_chat_history():
    if not os.path.exists('chat_history'):
        return None
    
    files = sorted(glob.glob('chat_history/*.txt'), reverse=True)[:3]
    if not files:
        return None
    
    history_content = []
    for file in files:
        with open(file, 'r', encoding='utf-8') as f:
            history_content.append(f.read())
    
    history_text = "\n".join(history_content)
    user_profile = extract_user_profile(history_text)
    
    return {
        #'raw_history': history_text,
        'user_profile': user_profile
    }

def save_message(file, role, content):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file.write(f"\n[{timestamp}] {role}:\n{content}\n")
    file.flush()

def chat_with_gpt():
    if not os.path.exists('chat_history'):
        os.makedirs('chat_history')
    
    filename = f"chat_history/chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    
    # Load and analyze chat history
    history_data = load_chat_history()
    
    with open(filename, 'w', encoding='utf-8') as f:
        # Initialize conversation with user profile context
        system_message = """You are a helpful assistant who maintains conversation context.
            Based on previous interactions, here's what I know about the user:
            {user_profile}
            
            Note: Use this profile only as reference to provide more personalized responses.
            Always prioritize current user instructions over historical preferences."""
            
        messages = [
            {"role": "system", "content": system_message.format(
                user_profile=json.dumps(history_data['user_profile'], indent=2) if history_data else "No previous history"
            )}
        ]
        
        print(f"\n💬 Chat with GPT (type 'k' to send, press Enter with no text to exit)")
        print(f"📝 Saving conversation to: {filename}")
        if history_data and history_data['user_profile']:
            print("👤 Loaded user profile from previous chats")
        print("----------------------------------------")
        
        save_message(f, "System", messages[0]["content"])
        
        while True:
            print("\nYou: ", end="")
            lines = []
            
            while True:
                try:
                    line = input()
                    # Check for Command+Enter (empty line with no actual content)
                    if line == "" and lines:  # If we have content and get an empty line
                        break
                    elif line.strip() == "":  # Empty line with no previous content = exit
                        lines = []
                        break
                    lines.append(line)
                except EOFError:
                    break
            
            if not lines:
                print("\n👋 Goodbye!")
                save_message(f, "System", "Chat ended")
                break
            
            user_input = "\n".join(lines)
            messages.append({"role": "user", "content": user_input})
            save_message(f, "User", user_input)
            
            try:
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=messages
                )
                
                assistant_response = response.choices[0].message.content
                print("\n🤖 Assistant:\n", assistant_response, "\n")
                
                messages.append({"role": "assistant", "content": assistant_response})
                save_message(f, "Assistant", assistant_response)
                
            except Exception as e:
                error_msg = f"Error: {str(e)}"
                print(f"\n❌ {error_msg}")
                save_message(f, "System", error_msg)
                continue

if __name__ == "__main__":
    chat_with_gpt()