import random
import re


class LessonService:
    LEVEL_MAP = {
        "A1": "A1",
        "A2": "A2",
        "B1": "B1",
        "B2": "B2",
        "C1": "C1",
        "C2": "C2",
        "🤔 Не знаю": "A1",
    }

    LANGUAGE_MAP = {
        "ru": "ru",
        "en": "en",
    }

    VOCABULARY = {
        "ru": {
            "A1": [
                ("hola", "привет"),
                ("adiós", "пока"),
                ("gracias", "спасибо"),
                ("por favor", "пожалуйста"),
                ("sí", "да"),
                ("no", "нет"),
                ("amigo", "друг"),
            ],
            "A2": [
                ("cuando", "когда"),
                ("dónde", "где"),
                ("porque", "потому что"),
                ("ayer", "вчера"),
                ("mañana", "завтра"),
                ("todavía", "еще"),
                ("aquí", "здесь"),
            ],
            "B1": [
                ("desafío", "вызов"),
                ("conseguir", "получать"),
                ("aunque", "хотя"),
                ("mejorar", "улучшать"),
                ("acuerdo", "соглашение"),
                ("pista", "подсказка"),
                ("firme", "твердый"),
            ],
            "B2": [
                ("sostenible", "устойчивый"),
                ("alcanzar", "достигать"),
                ("planificar", "планировать"),
                ("equilibrio", "равновесие"),
                ("desarrollar", "развивать"),
                ("considerar", "рассматривать"),
                ("preparar", "готовить"),
            ],
            "C1": [
                ("aprovechar", "использовать"),
                ("repercusión", "влияние"),
                ("supuestamente", "предположительно"),
                ("abrumador", "подавляющий"),
                ("relevante", "значимый"),
            ],
            "C2": [
                ("congruente", "согласующийся"),
                ("intrínseco", "неотъемлемый"),
                ("inequívoco", "однозначный"),
                ("adquisitivo", "приобретательный"),
                ("sostenibilidad", "устойчивость"),
            ],
        },
        "en": {
            "A1": [
                ("hola", "hello"),
                ("adiós", "goodbye"),
                ("gracias", "thank you"),
                ("por favor", "please"),
                ("sí", "yes"),
                ("no", "no"),
                ("amigo", "friend"),
            ],
            "A2": [
                ("cuando", "when"),
                ("dónde", "where"),
                ("porque", "because"),
                ("ayer", "yesterday"),
                ("mañana", "tomorrow"),
                ("todavía", "still"),
                ("aquí", "here"),
            ],
            "B1": [
                ("desafío", "challenge"),
                ("conseguir", "to get"),
                ("aunque", "although"),
                ("mejorar", "to improve"),
                ("acuerdo", "agreement"),
                ("pista", "clue"),
                ("firme", "firm"),
            ],
            "B2": [
                ("sostenible", "sustainable"),
                ("alcanzar", "to reach"),
                ("planificar", "to plan"),
                ("equilibrio", "balance"),
                ("desarrollar", "to develop"),
                ("considerar", "to consider"),
                ("preparar", "to prepare"),
            ],
            "C1": [
                ("aprovechar", "to take advantage"),
                ("repercusión", "impact"),
                ("supuestamente", "supposedly"),
                ("abrumador", "overwhelming"),
                ("relevante", "relevant"),
            ],
            "C2": [
                ("congruente", "coherent"),
                ("intrínseco", "intrinsic"),
                ("inequívoco", "unequivocal"),
                ("adquisitivo", "acquisitive"),
                ("sostenibilidad", "sustainability"),
            ],
        },
    }

    LESSONS = {
        "ru": {
            "A1": (
                "Урок A1:\n"
                "- Приветствия: hola, buenos días, buenas tardes.\n"
                "- Простые фразы: ¿Cómo estás?, Estoy bien.\n"
                "- Вопросы: ¿Qué?, ¿Dónde?, ¿Cuándo?\n"
                "- Диалог:\n"
                "A: Hola, ¿cómo estás?\n"
                "B: Muy bien, gracias.\n"
                "- Советы: повторяйте простые фразы вслух."
            ),
            "A2": (
                "Урок A2:\n"
                "- Времена: presente simple, pasado simple.\n"
                "- Фразы: Voy a estudiar, Quiero aprender español.\n"
                "- Словарь: cuando, dónde, porque, todavía, mañana.\n"
                "- Диалог:\n"
                "A: ¿A qué hora llegas?\n"
                "B: Llego a las seis.\n"
                "- Советы: описывайте свой день по-испански."
            ),
            "B1": (
                "Урок B1:\n"
                "- Структуры: subjuntivo, условные предложения.\n"
                "- Лексика: desafío, mejorar, acuerdo.\n"
                "- Диалог:\n"
                "A: Si tuviera tiempo, estudiaría más.\n"
                "B: Es un buen plan, pero necesitas práctica diaria.\n"
                "- Советы: читайте короткие тексты на испанском."
            ),
            "B2": (
                "Урок B2:\n"
                "- Тема: sostenibilidad, planificación, equilibrio.\n"
                "- Фразы: Para lograr un equilibrio, es importante planificar.\n"
                "- Диалог:\n"
                "A: ¿Qué opinas sobre el teletrabajo?\n"
                "B: Creo que es más sostenible si la planificación es buena.\n"
                "- Советы: обсуждайте текущие темы по-испански."
            ),
            "C1": (
                "Урок C1:\n"
                "- Тема: аргументация, обоснование мнения.\n"
                "- Фразы: Aunque parezca difícil, merece la pena intentarlo.\n"
                "- Диалог:\n"
                "A: ¿Cómo te sientes sobre el cambio climático?\n"
                "B: Es un desafío global que debemos abordar juntos.\n"
                "- Советы: анализируйте новости на испанском."
            ),
            "C2": (
                "Урок C2:\n"
                "- Тема: нюансы, устойчивые выражения, стиль.\n"
                "- Фразы: Ese enfoque es más congruente con los valores modernos.\n"
                "- Диалог:\n"
                "A: La sostenibilidad debe ser intrínseca en cada decisión.\n"
                "B: Exacto, el compromiso inequívoco es la clave.\n"
                "- Советы: работайте с длинными текстами и переводами."
            ),
        },
        "en": {
            "A1": (
                "Lesson A1:\n"
                "- Greetings: hola, buenos días, buenas tardes.\n"
                "- Simple phrases: ¿Cómo estás?, Estoy bien.\n"
                "- Questions: ¿Qué?, ¿Dónde?, ¿Cuándo?\n"
                "- Dialogue:\n"
                "A: Hola, ¿cómo estás?\n"
                "B: Muy bien, gracias.\n"
                "- Tip: repeat simple phrases aloud."
            ),
            "A2": (
                "Lesson A2:\n"
                "- Tenses: presente simple, pasado simple.\n"
                "- Phrases: Voy a estudiar, Quiero aprender español.\n"
                "- Vocabulary: cuando, dónde, porque, todavía, mañana.\n"
                "- Dialogue:\n"
                "A: ¿A qué hora llegas?\n"
                "B: Llego a las seis.\n"
                "- Tip: describe your day in Spanish."
            ),
            "B1": (
                "Lesson B1:\n"
                "- Structures: subjuntivo, conditional sentences.\n"
                "- Vocabulary: desafío, mejorar, acuerdo.\n"
                "- Dialogue:\n"
                "A: Si tuviera tiempo, estudiaría más.\n"
                "B: Es un buen plan, pero necesitas práctica diaria.\n"
                "- Tip: read short Spanish texts."
            ),
            "B2": (
                "Lesson B2:\n"
                "- Topic: sostenibilidad, planificación, equilibrio.\n"
                "- Phrases: Para lograr un equilibrio, es importante planificar.\n"
                "- Dialogue:\n"
                "A: ¿Qué opinas sobre el teletrabajo?\n"
                "B: Creo que es más sostenible si la planificación es buena.\n"
                "- Tip: discuss current topics in Spanish."
            ),
            "C1": (
                "Lesson C1:\n"
                "- Topic: argumentation, expressing opinions.\n"
                "- Phrases: Aunque parezca difícil, merece la pena intentarlo.\n"
                "- Dialogue:\n"
                "A: ¿Cómo te sientes sobre el cambio climático?\n"
                "B: Es un desafío global que debemos abordar juntos.\n"
                "- Tip: analyze news in Spanish."
            ),
            "C2": (
                "Lesson C2:\n"
                "- Topic: nuance, idioms, style.\n"
                "- Phrases: Ese enfoque es más congruente con los valores modernos.\n"
                "- Dialogue:\n"
                "A: La sostenibilidad debe ser intrínseca en cada decisión.\n"
                "B: Exacto, el compromiso inequívoco es la clave.\n"
                "- Tip: work with long texts and translations."
            ),
        },
    }

    DIALOGUES = {
        "ru": {
            "A1": [
                {
                    "title": "Короткий диалог A1",
                    "text": (
                        "A: Hola, ¿cómo estás?\n"
                        "B: Muy bien, gracias.\n"
                        "A: ¿Y tú?"
                    ),
                    "translation": (
                        "A: Привет, как дела?\n"
                        "B: Очень хорошо, спасибо.\n"
                        "A: А ты?"
                    ),
                },
            ],
            "A2": [
                {
                    "title": "Диалог A2",
                    "text": (
                        "A: ¿Dónde está la estación?\n"
                        "B: Está a tres cuadras.\n"
                        "A: Gracias."
                    ),
                    "translation": (
                        "A: Где находится станция?\n"
                        "B: В трёх кварталах.\n"
                        "A: Спасибо."
                    ),
                },
            ],
            "B1": [
                {
                    "title": "Диалог B1",
                    "text": (
                        "A: ¿Por qué quieres aprender español?\n"
                        "B: Para viajar y leer libros en оригинале.\n"
                        "A: ¡Qué buena idea!"
                    ),
                    "translation": (
                        "A: Почему ты хочешь учить испанский?\n"
                        "B: Чтобы путешествовать и читать книги в оригинале.\n"
                        "A: Какая хорошая идея!"
                    ),
                },
            ],
            "B2": [
                {
                    "title": "Диалог B2",
                    "text": (
                        "A: El proyecto requiere más planificación.\n"
                        "B: Sí, y necesitamos encontrar un equilibrio.\n"
                    ),
                    "translation": (
                        "A: Проект требует большей планировки.\n"
                        "B: Да, и нам нужно найти равновесие.\n"
                    ),
                },
            ],
            "C1": [
                {
                    "title": "Диалог C1",
                    "text": (
                        "A: Aunque la situación es compleja, hay oportunidades.\n"
                        "B: Estoy de acuerdo, pero debemos actuar con cuidado.\n"
                    ),
                    "translation": (
                        "A: Хотя ситуация сложная, есть возможности.\n"
                        "B: Согласен, но нужно действовать осторожно.\n"
                    ),
                },
            ],
            "C2": [
                {
                    "title": "Диалог C2",
                    "text": (
                        "A: La sostenibilidad debe ser intrínseca en cada decisión.\n"
                        "B: Exacto, solo así lograremos un cambio inequívoco.\n"
                    ),
                    "translation": (
                        "A: Устойчивость должна быть неотъемлемой в каждом решении.\n"
                        "B: Именно, только так мы добьёмся однозначного изменения.\n"
                    ),
                },
            ],
        },
        "en": {
            "A1": [
                {
                    "title": "Short dialogue A1",
                    "text": (
                        "A: Hola, ¿cómo estás?\n"
                        "B: Muy bien, gracias.\n"
                        "A: ¿Y tú?"
                    ),
                    "translation": (
                        "A: Hi, how are you?\n"
                        "B: Very well, thanks.\n"
                        "A: And you?"
                    ),
                },
            ],
            "A2": [
                {
                    "title": "Dialogue A2",
                    "text": (
                        "A: ¿Dónde está la estación?\n"
                        "B: Está a tres cuadras.\n"
                        "A: Gracias."
                    ),
                    "translation": (
                        "A: Where is the station?\n"
                        "B: It is three blocks away.\n"
                        "A: Thanks."
                    ),
                },
            ],
            "B1": [
                {
                    "title": "Dialogue B1",
                    "text": (
                        "A: ¿Por qué quieres aprender español?\n"
                        "B: Para viajar y leer libros en original.\n"
                        "A: ¡Qué buena idea!"
                    ),
                    "translation": (
                        "A: Why do you want to learn Spanish?\n"
                        "B: To travel and read books in the original.\n"
                        "A: What a great idea!"
                    ),
                },
            ],
            "B2": [
                {
                    "title": "Dialogue B2",
                    "text": (
                        "A: El proyecto requiere más planificación.\n"
                        "B: Sí, y necesitamos encontrar un equilibrio.\n"
                    ),
                    "translation": (
                        "A: The project requires more planning.\n"
                        "B: Yes, and we need to find a balance.\n"
                    ),
                },
            ],
            "C1": [
                {
                    "title": "Dialogue C1",
                    "text": (
                        "A: Aunque la situación es compleja, hay oportunidades.\n"
                        "B: Estoy de acuerdo, pero debemos actuar con cuidado.\n"
                    ),
                    "translation": (
                        "A: Although the situation is complex, there are opportunities.\n"
                        "B: I agree, but we must act carefully.\n"
                    ),
                },
            ],
            "C2": [
                {
                    "title": "Dialogue C2",
                    "text": (
                        "A: La sostenibilidad debe ser intrínseca en cada decisión.\n"
                        "B: Exacto, solo así lograremos un cambio inequívoco.\n"
                    ),
                    "translation": (
                        "A: Sustainability must be intrinsic in every decision.\n"
                        "B: Exactly, only then will we achieve an unequivocal change.\n"
                    ),
                },
            ],
        },
    }

    QUIZ_QUESTIONS = {
        "ru": {
            "A1": [
                {
                    "prompt": "Переведите на русский: 'Hola'",
                    "answers": ["привет", "здравствуй"],
                },
                {
                    "prompt": "Переведите на русский: 'Gracias'",
                    "answers": ["спасибо"],
                },
                {
                    "prompt": "Что означает 'buenos días'?",
                    "answers": ["добрый день", "доброе утро"],
                },
                {
                    "prompt": "Переведите на русский: 'Por favor'",
                    "answers": ["пожалуйста"],
                },
                {
                    "prompt": "Что означает 'adiós'?",
                    "answers": ["пока", "до свидания"],
                },
            ],
            "A2": [
                {
                    "prompt": "Переведите на русский: '¿Dónde está la estación?'",
                    "answers": ["где находится станция", "где станция"],
                },
                {
                    "prompt": "Переведите на русский: 'Mañana voy al mercado.'",
                    "answers": ["завтра я иду на рынок", "завтра я пойду на рынок"],
                },
                {
                    "prompt": "Что означает 'porque'?",
                    "answers": ["потому что"],
                },
                {
                    "prompt": "Переведите на русский: 'Todavía no'",
                    "answers": ["еще нет", "пока нет"],
                },
                {
                    "prompt": "Переведите на русский: 'Estoy cansado'",
                    "answers": ["я устал"],
                },
            ],
            "B1": [
                {
                    "prompt": "Переведите на русский: 'Si tuviera tiempo, estudiaría más.'",
                    "answers": ["если бы у меня было время, я бы учился больше", "если бы у меня было время, я бы учил больше"],
                },
                {
                    "prompt": "Что означает 'desafío'?",
                    "answers": ["вызов"],
                },
                {
                    "prompt": "Переведите на русский: 'Necesito practicar cada día.'",
                    "answers": ["мне нужно практиковаться каждый день", "нужно практиковаться каждый день"],
                },
                {
                    "prompt": "Что означает 'acuerdo'?",
                    "answers": ["соглашение"],
                },
                {
                    "prompt": "Переведите на русский: 'Es un buen plan.'",
                    "answers": ["это хороший план"],
                },
            ],
            "B2": [
                {
                    "prompt": "Переведите на русский: 'Para lograr un equilibrio, es importante planificar.'",
                    "answers": ["чтобы достичь равновесия, важно планировать"],
                },
                {
                    "prompt": "Что означает 'sostenible'?",
                    "answers": ["устойчивый"],
                },
                {
                    "prompt": "Переведите на русский: 'El proyecto requiere más planificación.'",
                    "answers": ["проект требует больше планирования", "проект требует большей планировки"],
                },
                {
                    "prompt": "Что означает 'equilibrio'?",
                    "answers": ["равновесие"],
                },
                {
                    "prompt": "Переведите на русский: 'Necesitamos encontrar un equilibrio.'",
                    "answers": ["нам нужно найти равновесие"],
                },
            ],
            "C1": [
                {
                    "prompt": "Переведите на русский: 'Aunque parezca difícil, merece la pena intentarlo.'",
                    "answers": ["хотя это кажется трудным, стоит попытаться"],
                },
                {
                    "prompt": "Что означает 'repercusión'?",
                    "answers": ["влияние"],
                },
                {
                    "prompt": "Переведите на русский: 'Debemos actuar con cuidado.'",
                    "answers": ["мы должны действовать осторожно"],
                },
                {
                    "prompt": "Что означает 'abrumador'?",
                    "answers": ["подавляющий"],
                },
                {
                    "prompt": "Переведите на русский: 'Es un desafío global.'",
                    "answers": ["это глобальный вызов"],
                },
            ],
            "C2": [
                {
                    "prompt": "Переведите на русский: 'La sostenibilidad debe ser intrínseca en cada decisión.'",
                    "answers": ["устойчивость должна быть неотъемлемой в каждом решении"],
                },
                {
                    "prompt": "Что означает 'inequívoco'?",
                    "answers": ["однозначный"],
                },
                {
                    "prompt": "Переведите на русский: 'El compromiso inequívoco es la clave.'",
                    "answers": ["однозначная приверженность является ключом"],
                },
                {
                    "prompt": "Что означает 'intrínseco'?",
                    "answers": ["неотъемлемый"],
                },
                {
                    "prompt": "Переведите на русский: 'Ese enfoque es más congruente con los valores modernos.'",
                    "answers": ["подход более согласуется с современными ценностями"],
                },
            ],
        },
        "en": {
            "A1": [
                {
                    "prompt": "Translate to English: 'Hola'",
                    "answers": ["hello"],
                },
                {
                    "prompt": "Translate to English: 'Gracias'",
                    "answers": ["thank you"],
                },
                {
                    "prompt": "What does 'buenos días' mean?",
                    "answers": ["good morning", "good day"],
                },
                {
                    "prompt": "Translate to English: 'Por favor'",
                    "answers": ["please"],
                },
                {
                    "prompt": "What does 'adiós' mean?",
                    "answers": ["goodbye", "bye"],
                },
            ],
            "A2": [
                {
                    "prompt": "Translate to English: '¿Dónde está la estación?'",
                    "answers": ["where is the station", "where is the train station"],
                },
                {
                    "prompt": "Translate to English: 'Mañana voy al mercado.'",
                    "answers": ["tomorrow i go to the market", "tomorrow i am going to the market"],
                },
                {
                    "prompt": "What does 'porque' mean?",
                    "answers": ["because"],
                },
                {
                    "prompt": "Translate to English: 'Todavía no'",
                    "answers": ["not yet"],
                },
                {
                    "prompt": "Translate to English: 'Estoy cansado'",
                    "answers": ["i am tired", "i'm tired"],
                },
            ],
            "B1": [
                {
                    "prompt": "Translate to English: 'Si tuviera tiempo, estudiaría más.'",
                    "answers": ["if i had time, i would study more"],
                },
                {
                    "prompt": "What does 'desafío' mean?",
                    "answers": ["challenge"],
                },
                {
                    "prompt": "Translate to English: 'Necesito practicar cada día.'",
                    "answers": ["i need to practice every day", "i need to practice daily"],
                },
                {
                    "prompt": "What does 'acuerdo' mean?",
                    "answers": ["agreement"],
                },
                {
                    "prompt": "Translate to English: 'Es un buen plan.'",
                    "answers": ["it's a good plan", "it is a good plan"],
                },
            ],
            "B2": [
                {
                    "prompt": "Translate to English: 'Para lograr un equilibrio, es importante planificar.'",
                    "answers": ["to achieve a balance, it is important to plan", "to achieve balance, it is important to plan"],
                },
                {
                    "prompt": "What does 'sostenible' mean?",
                    "answers": ["sustainable"],
                },
                {
                    "prompt": "Translate to English: 'El proyecto requiere más planificación.'",
                    "answers": ["the project requires more planning"],
                },
                {
                    "prompt": "What does 'equilibrio' mean?",
                    "answers": ["balance"],
                },
                {
                    "prompt": "Translate to English: 'Necesitamos encontrar un equilibrio.'",
                    "answers": ["we need to find a balance", "we need to find balance"],
                },
            ],
            "C1": [
                {
                    "prompt": "Translate to English: 'Aunque parezca difícil, merece la pena intentarlo.'",
                    "answers": ["although it seems difficult, it is worth trying"],
                },
                {
                    "prompt": "What does 'repercusión' mean?",
                    "answers": ["impact"],
                },
                {
                    "prompt": "Translate to English: 'Debemos actuar con cuidado.'",
                    "answers": ["we must act carefully", "we should act carefully"],
                },
                {
                    "prompt": "What does 'abrumador' mean?",
                    "answers": ["overwhelming"],
                },
                {
                    "prompt": "Translate to English: 'Es un desafío global.'",
                    "answers": ["it's a global challenge", "it is a global challenge"],
                },
            ],
            "C2": [
                {
                    "prompt": "Translate to English: 'La sostenibilidad debe ser intrínseca en cada decisión.'",
                    "answers": ["sustainability must be intrinsic in every decision"],
                },
                {
                    "prompt": "What does 'inequívoco' mean?",
                    "answers": ["unequivocal"],
                },
                {
                    "prompt": "Translate to English: 'El compromiso inequívoco es la clave.'",
                    "answers": ["unequivocal commitment is the key", "the unequivocal commitment is the key"],
                },
                {
                    "prompt": "What does 'intrínseco' mean?",
                    "answers": ["intrinsic"],
                },
                {
                    "prompt": "Translate to English: 'Ese enfoque es más congruente con los valores modernos.'",
                    "answers": ["that approach is more congruent with modern values"],
                },
            ],
        },
    }

    @classmethod
    def normalize_level(cls, level: str) -> str:
        return cls.LEVEL_MAP.get(level, "A1")

    @classmethod
    def normalize_language(cls, language: str) -> str:
        return cls.LANGUAGE_MAP.get(language, "ru")

    @classmethod
    def get_vocabulary(cls, level: str, language: str = "ru") -> list[tuple[str, str]]:
        lang = cls.normalize_language(language)
        return cls.VOCABULARY[lang].get(
            cls.normalize_level(level),
            cls.VOCABULARY[lang]["A1"],
        )

    @classmethod
    def get_lesson(cls, level: str, language: str = "ru") -> str:
        lang = cls.normalize_language(language)
        return cls.LESSONS[lang].get(
            cls.normalize_level(level),
            cls.LESSONS[lang]["A1"],
        )

    @classmethod
    def get_dialogue(cls, level: str, language: str = "ru") -> dict:
        lang = cls.normalize_language(language)
        level_key = cls.normalize_level(level)
        dialogue_list = cls.DIALOGUES[lang].get(level_key, cls.DIALOGUES[lang]["A1"])
        return random.choice(dialogue_list)

    @classmethod
    def get_quiz_questions(cls, level: str, language: str = "ru") -> list[dict]:
        lang = cls.normalize_language(language)
        question_list = cls.QUIZ_QUESTIONS[lang].get(
            cls.normalize_level(level),
            cls.QUIZ_QUESTIONS[lang]["A1"],
        )
        sample_size = min(5, len(question_list))
        return random.sample(question_list, sample_size)

    @classmethod
    def get_quiz_question(cls, level: str, language: str = "ru") -> dict:
        questions = cls.get_quiz_questions(level, language)
        return random.choice(questions) if questions else cls.QUIZ_QUESTIONS[cls.normalize_language(language)]["A1"][0]

    @classmethod
    def normalize_text(cls, text: str) -> str:
        text = text.lower().strip()
        text = re.sub(r"[\W_]+", " ", text, flags=re.UNICODE)
        return text.strip()

    @classmethod
    def check_answer(cls, user_answer: str, correct_answers: list[str]) -> bool:
        normalized = cls.normalize_text(user_answer)
        for answer in correct_answers:
            if normalized == cls.normalize_text(answer):
                return True
        return False

    @classmethod
    async def get_progress(cls, user) -> str:
        lang = cls.normalize_language(user.language)
        level = cls.normalize_level(user.level)

        if lang == "en":
            return (
                f"📈 Your progress:\n"
                f"Level: {level}\n"
                f"Goal: {user.goal or 'not set'}\n"
                f"Daily time: {user.daily_time or 'not set'} min\n"
                f"Email: {user.email or 'not set'}\n"
                f"Notifications: {'enabled' if user.notifications_enabled else 'disabled'}"
            )

        return (
            f"📈 Ваш прогресс:\n"
            f"Уровень: {level}\n"
            f"Цель: {user.goal or 'не указана'}\n"
            f"Время в день: {user.daily_time or 'не указано'} минут\n"
            f"Почта: {user.email or 'не указана'}\n"
            f"Уведомления: {'включены' if user.notifications_enabled else 'выключены'}"
        )

    @classmethod
    async def get_user_level(cls, user) -> str:
        return cls.normalize_level(user.level)
