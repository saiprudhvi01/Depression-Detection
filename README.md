# Depression Detection & Music Therapy App

A web application that analyzes text input to detect depression levels and provides therapeutic music recommendations based on the assessment.

## Features

### Depression Detection Levels

The app categorizes depression into four levels based on keyword analysis:

#### 1. **Severe Depression (75-100%)**
- **Indicators**: Suicidal thoughts, complete hopelessness, inability to function
- **Music Therapy**: Classical, Ambient, Nature Sounds
- **Folder Used**: `Sad/`

#### 2. **Moderate Depression (50-74%)**
- **Indicators**: Persistent sadness, loss of interest, sleep/appetite changes
- **Music Therapy**: Lo-fi, Soft Classical, Acoustic
- **Folder Used**: `Calm/`

#### 3. **Mild Depression (25-49%)**
- **Indicators**: Occasional sadness, low energy, mild motivation issues
- **Music Therapy**: Indie, Soft Pop, Folk
- **Folder Used**: `Neutral/`

#### 4. **Minimal Depression (0-24%)**
- **Indicators**: Normal emotional responses, generally good functioning
- **Music Therapy**: Pop, Upbeat, Feel-Good
- **Folder Used**: `Happy/`

## Input Examples & Expected Outputs

### Severe Depression Examples

**Input**: "I feel completely worthless and hopeless, I think about ending it all, I'm a burden to everyone, I don't see any point in living anymore, I want to disappear, everyone hates me, I hate myself, I'm dead inside"

**Expected Output**:
- Depression Level: **Severe**
- Depression Percentage: **90-98%**
- Music: Songs from `Sad/` folder
- Recommendations: Contact mental health professional immediately, call crisis hotline

---

**Input**: "I'm completely broken and shattered, can't feel anything anymore, I'm drowning in sorrow, this is endless pain, living nightmare, no hope left, can't fight anymore, why am I alive, what's the point"

**Expected Output**:
- Depression Level: **Severe** 
- Depression Percentage: **85-95%**
- Music: Songs from `Sad/` folder

---

**Input**: "I want to die, don't want to exist anymore, erase me from this world, unbearable suffering, constant agony, soul crushed, spirit broken, no future, darkness consumes me completely"

**Expected Output**:
- Depression Level: **Severe**
- Depression Percentage: **88-96%**
- Music: Songs from `Sad/` folder

### Moderate Depression Examples

**Input**: "I've been feeling very depressed and sad lately, I cry all the time, I feel lonely and isolated, I've lost interest in everything I used to enjoy, can't sleep properly, no appetite, pushing everyone away"

**Expected Output**:
- Depression Level: **Moderate**
- Depression Percentage: **65-75%**
- Music: Songs from `Calm/` folder
- Recommendations: Schedule appointment with mental health professional, consider therapy

---

**Input**: "I'm heartbroken and devastated, I feel miserable and gloomy, I can't sleep well at night, I feel like a failure, I'm always anxious and worried, can't focus on anything, no energy to do daily tasks"

**Expected Output**:
- Depression Level: **Moderate**
- Depression Percentage: **60-70%**
- Music: Songs from `Calm/` folder

---

**Input**: "I feel empty inside, nothing brings me joy anymore, I'm overwhelmed by life, simple tasks feel impossible, I stay in bed all day, I'm irritable and snap at people, I have physical pain and headaches"

**Expected Output**:
- Depression Level: **Moderate**
- Depression Percentage: **62-72%**
- Music: Songs from `Calm/` folder

### Mild Depression Examples

**Input**: "I've been feeling a bit down and sad lately, I'm tired and unmotivated, sometimes I feel blue and withdrawn, I'm a bit worried about things, can't concentrate well, feeling kinda off"

**Expected Output**:
- Depression Level: **Mild**
- Depression Percentage: **35-45%**
- Music: Songs from `Neutral/` folder
- Recommendations: Talk to counselor, exercise regularly, maintain social connections

---

**Input**: "I'm feeling unhappy and gloomy, I'm exhausted and drained, I feel apathetic and uninterested in things, I'm confused about my life, having trouble sleeping, mild anxiety about future"

**Expected Output**:
- Depression Level: **Mild**
- Depression Percentage: **30-40%**
- Music: Songs from `Neutral/` folder

---

**Input**: "I'm slightly depressed, feeling out of sorts, lost my motivation, sometimes I feel disconnected and spacey, minor headaches, emotional ups and downs, second guessing myself a lot"

**Expected Output**:
- Depression Level: **Mild**
- Depression Percentage: **32-42%**
- Music: Songs from `Neutral/` folder

### Minimal Depression Examples

**Input**: "I'm feeling okay and fine today, I'm content with my life, I feel happy and cheerful, I'm grateful for what I have, sleeping well, enjoying my activities"

**Expected Output**:
- Depression Level: **Minimal**
- Depression Percentage: **5-15%**
- Music: Songs from `Happy/` folder
- Recommendations: Continue healthy lifestyle habits, maintain social connections

---

**Input**: "I feel great and awesome today, I'm excited about my projects, I feel confident and successful, I'm optimistic about the future, full of energy, mentally clear and focused"

**Expected Output**:
- Depression Level: **Minimal**
- Depression Percentage: **0-10%**
- Music: Songs from `Happy/` folder

---

**Input**: "Doing really well, feeling balanced and stable, emotionally steady, good relationships, handling stress well, sleeping good, physically healthy, positive outlook on life"

**Expected Output**:
- Depression Level: **Minimal**
- Depression Percentage: **2-8%**
- Music: Songs from `Happy/` folder

## Key Detection Keywords

### Severe Depression Keywords:
- **Direct suicidal thoughts**: suicidal, kill myself, end it all, want to die
- **Complete hopelessness**: worthless, hopeless, pointless, meaningless, no purpose
- **Self-hatred**: i hate myself, disgusting, pathetic, failure at life, burden
- **Existential pain**: dead inside, soul crushed, spirit broken, can't feel anything
- **Extreme suffering**: unbearable, agony, torment, endless pain, constant suffering
- **Desperation**: can't go on, can't fight anymore, give up, no escape
- **Dark metaphors**: drowning in sorrow, darkness consumes me, living nightmare
- **Self-elimination**: disappear, vanish, erase myself, don't want to exist

### Moderate Depression Keywords:
- **Core depression**: depressed, sad, lonely, miserable, gloomy, blue
- **Emotional pain**: heartbroken, devastated, crushed, sorrowful, grief, anguish
- **Physical symptoms**: can't sleep, insomnia, no appetite, weight change, headaches
- **Cognitive issues**: can't focus, brain fog, memory issues, can't think clearly
- **Functional impairment**: can't function, daily tasks hard, everything is difficult
- **Social withdrawal**: pushing people away, avoiding friends, isolating myself
- **Anhedonia**: nothing brings joy, lost interest, can't enjoy anything, numb to happiness
- **Self-criticism**: my fault, blaming myself, ashamed of myself, hard on myself
- **Physical manifestations**: exhausted, drained, burned out, no energy, overwhelmed

### Mild Depression Keywords:
- **Subtle sadness**: a little sad, kinda down, feeling off, not myself, out of sorts
- **Reduced motivation**: unmotivated, lazy, apathetic, uninterested, no drive
- **Minor anxiety**: slightly anxious, a bit nervous, mildly worried, concerned
- **Cognitive fog**: confused, uncertain, doubtful, hesitant, second guessing
- **Physical discomfort**: tired, exhausted, drained, mild headaches, tension
- **Emotional variability**: moody, irritable sometimes, emotional ups and downs
- **Mild detachment**: disconnected, detached, spacey, dreamlike, unreal
- **Reduced engagement**: less interested, not as excited, mildly bored, reduced interest

### Minimal Depression Keywords:
- **Positive states**: happy, joyful, cheerful, excited, enthusiastic, optimistic
- **Well-being**: content, satisfied, pleased, grateful, blessed, feeling good
- **Functionality**: balanced, stable, steady, consistent, calm, peaceful
- **Energy & focus**: energetic, motivated, productive, focused, clear minded
- **Social health**: connected, supported, loved, valued, appreciated
- **Coping abilities**: resilient, adaptable, handling stress well, good coping skills
- **Life satisfaction**: purpose driven, meaningful life, sense of direction, goals
- **Physical health**: sleeping well, good appetite, physically healthy, active

## How It Works

1. **Text Analysis**: The app preprocesses input text (lowercase, remove punctuation)
2. **Keyword Scoring**: Each keyword is weighted based on severity level
3. **Percentage Calculation**: Complex algorithm calculates depression percentage
4. **Level Determination**: Based on percentage ranges and keyword dominance
5. **Music Recommendation**: Maps depression level to appropriate music folder
6. **Assessment Display**: Shows warning signs and professional recommendations

## Important Disclaimer

⚠️ **This application is not a substitute for professional medical diagnosis.** 
Always consult with qualified mental health professionals for proper evaluation and treatment. If you're having suicidal thoughts, please contact emergency services or crisis hotlines immediately.

## Installation & Usage

1. Install dependencies: `pip install -r requirements.txt`
2. Run the app: `python app.py`
3. Open browser: `http://127.0.0.1:5000`
4. Enter your feelings/thoughts in the text area
5. Click "Analyze Mental Health" to get assessment and music recommendations

## Music Folders

Ensure your music files are organized in the following folders:
- `music/Happy/` - For minimal depression
- `music/Neutral/` - For mild depression  
- `music/Calm/` - For moderate depression
- `music/Sad/` - For severe depression

Supported audio formats: `.mp3`, `.wav`, `.ogg`, `.m4a`
