from flask import Flask, render_template, request, send_from_directory
import random
import string
import os

app = Flask(__name__)

# ---------- Depression Detection Keywords ----------
depression_keywords = {
    "severe": [
        "suicidal","worthless","hopeless","empty","numb","dead","death","kill myself",
        "end it all","no reason to live","burden","useless","better off dead","can't go on",
        "give up","nothing matters","pointless","meaningless","unbearable","suffering",
        "agony","torment","torture","hell","nightmare","trapped","no escape",
        "completely broken","shattered","destroyed","ruined","finished","done for",
        "can't feel anything","dead inside","soul crushed","spirit broken","heart destroyed",
        "want to die","don't want to exist","disappear","vanish","erase myself","end my pain",
        "no future","darkness consumes me","drowning in sorrow","can't breathe","suffocating",
        "everyone hates me","i hate myself","disgusting","pathetic","failure at life",
        "why am i alive","what's the point","no purpose","lost my will","can't fight anymore",
        "bleeding inside","invisible wounds","scarred soul","broken beyond repair",
        "living nightmare","endless pain","constant suffering","no light","no hope left"
    ],
    "moderate": [
        "depressed","sad","lonely","cry","crying","tears","heartbroken","devastated",
        "miserable","gloomy","blue","downcast","somber","tearful","wistful","pensive",
        "forlorn","despondent","dejected","crushed","melancholy","sorrowful","grief",
        "pain","hurt","ache","suffering","agony","misery","despair","anguish",
        "darkness","night","winter","cold","storm","rain","lost","alone",
        "isolated","abandoned","neglected","forgotten","unwanted","unloved","hated",
        "failure","defeat","rejection","disappointment","regret","guilt","shame",
        "can't sleep","sleepless nights","insomnia","no appetite","overeating","weight change",
        "can't focus","concentration problems","memory issues","brain fog","can't think clearly",
        "no energy","exhausted","drained","fatigued","burned out","no motivation",
        "don't want to get out of bed","stay in bed all day","can't function","daily tasks hard",
        "everything is difficult","simple tasks feel impossible","overwhelmed by life",
        "pushing people away","avoiding friends","social withdrawal","isolating myself",
        "irritable","angry","frustrated","snapping at people","short temper","easily annoyed",
        "physical pain","headaches","body aches","stomach problems","unexplained pain",
        "anxious","worried","panic","racing heart","can't breathe properly","chest tightness",
        "feeling empty inside","hollow","void","nothing brings joy","lost interest",
        "can't enjoy anything","no pleasure","anhedonia","numb to happiness",
        "thinking about death","death thoughts","dark thoughts","negative thinking",
        "self criticism","hard on myself","blaming myself","my fault","ashamed of myself"
    ],
    "mild": [
        "sad","down","low","unhappy","blue","gloomy","melancholy","pensive",
        "thoughtful","quiet","withdrawn","tired","exhausted","drained","fatigued",
        "unmotivated","lazy","apathetic","indifferent","bored","uninterested","dull",
        "worried","concerned","anxious","nervous","stressed","overwhelmed","pressured",
        "confused","uncertain","doubtful","hesitant","indecisive","unsure","unclear",
        "a little sad","kinda down","feeling off","not myself","out of sorts",
        "slightly depressed","mildly depressed","somewhat depressed","a bit depressed",
        "lost motivation","no drive","lack of energy","feeling sluggish","slow",
        "minor sadness","occasional sadness","sometimes sad","on and off sadness",
        "feeling empty sometimes","occasionally numb","sometimes disconnected",
        "sleep problems","trouble sleeping","waking up tired","restless sleep",
        "appetite changes","eating less","eating more","comfort eating",
        "difficulty concentrating","hard to focus","mind wandering","distracted",
        "minor anxiety","slightly anxious","a bit nervous","mildly worried",
        "feeling disconnected","detached","spacey","unreal","dreamlike",
        "reduced interest","less interested","not as excited","mildly bored",
        "emotional ups and downs","moody","irritable sometimes","sensitive",
        "physical symptoms","mild headaches","tension","slight fatigue",
        "negative thoughts","pessimistic","glass half empty","seeing negatives",
        "self doubt","questioning myself","unsure about decisions","second guessing"
    ],
    "minimal": [
        "okay","fine","normal","average","regular","standard","typical","ordinary",
        "balanced","stable","steady","consistent","moderate","calm","peaceful",
        "relaxed","comfortable","at ease","content","satisfied","pleased","glad",
        "happy","joyful","cheerful","excited","enthusiastic","optimistic","hopeful",
        "confident","proud","successful","accomplished","grateful","blessed",
        "feeling good","doing well","great","excellent","fantastic","wonderful",
        "energetic","motivated","productive","focused","clear minded","alert",
        "sleeping well","good appetite","enjoying life","interested in things",
        "socially active","connected","supported","loved","valued","appreciated",
        "positive outlook","optimistic","hopeful","forward looking","planning ahead",
        "emotionally stable","balanced mood","even tempered","calm demeanor",
        "good coping skills","handling stress well","resilient","adaptable",
        "healthy relationships","good support system","connected to others",
        "purpose driven","meaningful life","sense of direction","goals",
        "self accepting","self confident","comfortable with myself","at peace",
        "physically healthy","feeling strong","good energy level","active",
        "mentally clear","sharp thinking","good memory","focused attention",
        "generally positive","looking forward","expecting good","hopeful about future"
    ]
}

# ---------- Music Recommendations for Depression Levels ----------
music_recommendations = {
    "severe": {
        "genres": ["Classical", "Ambient", "Nature Sounds"],
        "songs": [
            "Clair de Lune - Claude Debussy",
            "Weightless - Marconi Union",
            "River Flows in You - Yiruma",
            "Spiegel im Spiegel - Arvo Pärt",
            "Gymnopédie No.1 - Erik Satie"
        ]
    },
    "moderate": {
        "genres": ["Lo-fi", "Soft Classical", "Acoustic"],
        "songs": [
            "Study Lo-fi Hip Hop Mix",
            "Mad World - Gary Jules",
            "Hurt - Johnny Cash",
            "Blackbird - The Beatles",
            "The Night We Met - Lord Huron"
        ]
    },
    "mild": {
        "genres": ["Indie", "Soft Pop", "Folk"],
        "songs": [
            "Ho Hey - The Lumineers",
            "Banana Pancakes - Jack Johnson",
            "Better Together - Jack Johnson",
            "Little Talks - Of Monsters and Men",
            "Home - Edward Sharpe & The Magnetic Zeros"
        ]
    },
    "minimal": {
        "genres": ["Pop", "Upbeat", "Feel-Good"],
        "songs": [
            "Happy - Pharrell Williams",
            "Can't Stop the Feeling - Justin Timberlake", 
            "Uptown Funk - Mark Ronson ft. Bruno Mars",
            "Shake It Off - Taylor Swift",
            "Good as Hell - Lizzo"
        ]
    }
}

# ---------- Depression Assessment ----------
depression_assessment = {
    "severe": {
        "percentage_range": "75-100%",
        "description": "Severe depression symptoms detected. Immediate professional help recommended.",
        "recommendations": [
            "Contact a mental health professional immediately",
            "Call crisis hotline: 988 (US) or local emergency services",
            "Reach out to trusted friends or family",
            "Remove access to means of self-harm",
            "Consider emergency room visit if having suicidal thoughts"
        ],
        "warning_signs": [
            "Suicidal thoughts or behaviors",
            "Complete loss of hope",
            "Inability to function in daily life",
            "Extreme emotional pain"
        ]
    },
    "moderate": {
        "percentage_range": "50-74%",
        "description": "Moderate depression symptoms detected. Professional help strongly recommended.",
        "recommendations": [
            "Schedule appointment with mental health professional",
            "Consider therapy or counseling",
            "Discuss medication options with doctor",
            "Build support network",
            "Practice self-care regularly"
        ],
        "warning_signs": [
            "Persistent sadness affecting daily life",
            "Loss of interest in activities",
            "Sleep and appetite changes",
            "Difficulty concentrating"
        ]
    },
    "mild": {
        "percentage_range": "25-49%",
        "description": "Mild depression symptoms detected. Consider seeking support.",
        "recommendations": [
            "Talk to a counselor or therapist",
            "Exercise regularly",
            "Maintain social connections",
            "Practice stress management",
            "Monitor symptoms closely"
        ],
        "warning_signs": [
            "Occasional sadness or low mood",
            "Minor sleep or appetite changes",
            "Reduced energy levels",
            "Mild difficulty with motivation"
        ]
    },
    "minimal": {
        "percentage_range": "0-24%",
        "description": "Minimal to no depression symptoms detected. Continue maintaining good mental health.",
        "recommendations": [
            "Continue healthy lifestyle habits",
            "Maintain social connections",
            "Practice regular self-care",
            "Monitor mental health regularly",
            "Seek help if symptoms worsen"
        ],
        "warning_signs": [
            "Normal emotional responses to life stressors",
            "Generally good mood and functioning",
            "Healthy coping mechanisms",
            "Good social support"
        ]
    }
}

# ---------- Functions ----------
def preprocess(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return text

def get_music_files(level):
    # Map depression levels to existing mood folders
    folder_mapping = {
        "severe": "Sad",
        "moderate": "Calm", 
        "mild": "Neutral",
        "minimal": "Happy"
    }
    
    mood_folder = folder_mapping.get(level, "Neutral")
    music_dir = os.path.join(os.path.dirname(__file__), 'music', mood_folder)
    if os.path.exists(music_dir):
        music_files = [f for f in os.listdir(music_dir) if f.endswith(('.mp3', '.wav', '.ogg', '.m4a'))]
        return music_files
    return []

def detect_depression(text):
    text = preprocess(text)
    words = text.split()
    scores = {}
    
    # Calculate scores for each depression level
    for level, keywords in depression_keywords.items():
        score = 0
        keyword_matches = 0
        
        for keyword in keywords:
            # Check for exact word matches
            keyword_count = words.count(keyword)
            if keyword_count > 0:
                # Weight by severity level
                weight = 1
                if level == "severe":
                    weight = 4.0  # Highest weight for severe symptoms
                elif level == "moderate":
                    weight = 2.5
                elif level == "mild":
                    weight = 1.5
                elif level == "minimal":
                    weight = 0.5  # Lowest weight for minimal symptoms
                
                # Additional weight for longer, more specific keywords
                weight += (len(keyword) - 4) * 0.1 if len(keyword) > 4 else 0
                
                score += keyword_count * weight
                keyword_matches += keyword_count
                
            # Check for partial matches (for compound words)
            for word in words:
                if keyword in word and word != keyword:
                    partial_weight = weight * 0.3
                    score += partial_weight
        
        # Bonus for multiple different keywords from same level
        if keyword_matches >= 2:
            score *= 1.2
        elif keyword_matches >= 3:
            score *= 1.4
            
        scores[level] = score
    
    # Calculate depression percentage
    total_score = sum(scores.values())
    if total_score == 0:
        return "minimal", 0, depression_assessment["minimal"]
    
    # Weight the scores to calculate percentage
    weighted_scores = {
        "severe": scores["severe"] * 4,
        "moderate": scores["moderate"] * 2.5,
        "mild": scores["mild"] * 1.5,
        "minimal": scores["minimal"] * 0.5
    }
    
    total_weighted = sum(weighted_scores.values())
    depression_percentage = min(100, (total_weighted / (total_weighted + 50)) * 100)  # Normalize to 0-100
    
    # Determine depression level based on percentage
    if depression_percentage >= 75:
        level = "severe"
    elif depression_percentage >= 50:
        level = "moderate"
    elif depression_percentage >= 25:
        level = "mild"
    else:
        level = "minimal"
    
    # Override with highest scoring level if significantly different
    highest_score_level = max(scores, key=scores.get)
    if scores[highest_score_level] > scores[level] * 1.5:
        level = highest_score_level
        # Recalculate percentage based on dominant level
        if level == "severe":
            depression_percentage = max(depression_percentage, 75)
        elif level == "moderate":
            depression_percentage = max(depression_percentage, 50)
        elif level == "mild":
            depression_percentage = max(depression_percentage, 25)
    
    return level, round(depression_percentage, 1), depression_assessment[level]

# ---------- Routes ----------
@app.route("/", methods=["GET", "POST"])
def index():
    depression_level = None
    depression_percentage = None
    assessment = None
    songs = []
    music_files = []
    genres = None
    user_text = ""

    if request.method == "POST":
        user_text = request.form["text"]
        depression_level, depression_percentage, assessment = detect_depression(user_text)
        
        # Get music recommendations based on depression level
        folder_mapping = {
            "severe": "Sad",
            "moderate": "Calm", 
            "mild": "Neutral",
            "minimal": "Happy"
        }
        
        mood_folder = folder_mapping.get(depression_level, "Neutral")
        music_file_list = get_music_files(depression_level)
        if music_file_list:
            for file in music_file_list:
                music_files.append(f"/music/{mood_folder}/{file}")
                songs.append(file)
        else:
            # Fallback to placeholder if no music files found
            songs = music_recommendations[depression_level]["songs"]
            music_files = []
        
        genres = ", ".join(music_recommendations[depression_level]["genres"])

    return render_template(
        "index.html",
        depression_level=depression_level,
        depression_percentage=depression_percentage,
        assessment=assessment,
        songs=songs,
        music_files=music_files,
        genres=genres,
        user_text=user_text
    )

@app.route("/music/<mood>/<filename>")
def serve_music(mood, filename):
    music_dir = os.path.join(os.path.dirname(__file__), 'music', mood)
    return send_from_directory(music_dir, filename)

if __name__ == "__main__":
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
