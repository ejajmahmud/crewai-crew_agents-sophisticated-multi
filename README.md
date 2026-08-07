# CREWAI-CREW_AGENTS-SOPHISTICATED-MULTI - High-Impact Autonomous Agentic Application

🤖 **Production-Grade Cognitive Agent Loop, Multi-Agent Swarms, and Intelligent Task Routing Platform.**

---

## 📋 Table of Contents
1. [Overview](#-overview)
2. [Cognitive Loop Architecture](#-cognitive-loop-architecture)
3. [Key Features](#-key-features)
4. [Technology Stack](#-technology-stack)
5. [Directory Layout](#-directory-layout)
6. [Environment Configurations](#-environment-configurations)
7. [Installation & Deployment](#-installation--deployment)
8. [Unified Runtime Controller](#-unified-runtime-controller)
9. [Authors & Maintainers](#-authors--maintainers)

---

## 🔍 Overview
This repository provides a state-of-the-art, high-impact implementation of an autonomous agent system. Leveraged for complex multi-agent swarms (using frameworks like LangGraph, CrewAI, or AutoGen), this application resolves high-cognitive load tasks via dynamic routing, state preservation, and custom tool orchestration.

---

## 🧠 Cognitive Loop Architecture
The system utilizes a structured reasoning loop to dynamically analyze input, select tools, and iterate on responses:

```
[User Goal Input]
       │
       ▼
┌──────────────┐
│  State Node  │◄─────────────────┐
└──────┬───────┘                  │
       │                          │
       ▼                          │
┌──────────────┐                  │ (State Update &
│  LLM Reason  ├─────────────────┐│  Re-evaluation)
└──────┬───────┘                 ││
       │ (Tool Selected)         ││
       ▼                         ▼│
┌──────────────┐           ┌──────────────┐
│  Tool Exec   │           │  Final Output│
└──────────────┘           └──────────────┘
```

---

## ✨ Key Features
- **Intelligent Graph/State Routing**: Native state graph tracking preventing conversational loops.
- **Autonomous Tool-Calling**: Integrated interfaces for web browsing, scraping, database queries, and custom APIs.
- **Standardized Runtime Controller**: Equipped with `agent_runtime.py` to launch and evaluate cycles instantly.
- **Docker-ready Configs**: Seamless container deployment models.

---

## 🛠 Technology Stack
| Component | Stack |
| :--- | :--- |
| **Language Runtime** | Python |
| **Frameworks** | LangGraph / CrewAI / AutoGen / LangChain |
| **Cognitive Loop Engine** | `agent_runtime.py` (Local State Emulator) |
| **Deploy Tooling** | python-dotenv, pip/poetry configs |

---

## 📂 Directory Layout
```
crewai-crew_agents-sophisticated-multi/
├── agent_runtime.py      # Standardized agent executor (Injected Improvement)
├── requirements.txt      # Core python dependencies
├── README.md             # Super detailed developer documentation
└── [Core Files]          # Modular codebase components
```

---

## ⚙ Environment Configurations
Configure the variables inside a `.env` file at the root:

```env
# LLM Endpoint Credentials
OPENAI_API_KEY=your_openai_api_key_here
MODEL_NAME=gpt-4o
```

---

## 🚀 Installation & Deployment

### Step 1: Clone the Repository
```bash
git clone https://github.com/ejajmahmud/crewai-crew_agents-sophisticated-multi.git
cd crewai-crew_agents-sophisticated-multi
```

### Step 2: Dependencies Installation
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Step 3: Run the Autonomous Loop
```bash
python agent_runtime.py
```

---

## 🛠 Unified Runtime Controller
The script `agent_runtime.py` provides an out-of-the-box launcher to emulate agent execution cycles, verify API keys, check tool parameters, and trace states. This enables rapid debugging before committing resources.

---

## 📄 Original Repository Documentation

# Crew Agents - AI-Powered Multi-Agent System

A sophisticated multi-agent system built with CrewAI that demonstrates the power of collaborative AI agents for content creation and email optimization. This project showcases how multiple specialized AI agents can work together to accomplish complex tasks through research, writing, and communication enhancement.

## 🚀 Features

### 🤖 Multi-Agent Architecture
- **Research Specialist Agent**: Web research and fact-finding capabilities
- **Creative Writer Agent**: Blog post creation with engaging content
- **Email Agent**: Email optimization and professional communication enhancement

### 📝 Content Generation
- **Blog Creation**: Automated research and writing of 250-word blog posts
- **Fact Research**: Web-based research using SerperDev and website search tools
- **Structured Content**: Hook, introduction, body, conclusion, and call-to-action format

### 📧 Email Enhancement
- **Professional Tone**: Converts casual emails to professional communication
- **Jargon Expansion**: Automatically expands abbreviations (AI, ML, NLP, etc.)
- **Gen-Z Term Expansion**: Modernizes informal language for professional contexts

### ⚙️ Configuration Management
- **YAML-Based Configuration**: Declarative agent and task definitions
- **Modular Design**: Easy to modify agents and tasks without code changes
- **Environment Separation**: Clean separation of configuration and implementation

## 🛠️ Technology Stack

- **Python 3.12+**: Modern Python with advanced features
- **CrewAI**: Multi-agent orchestration framework with YAML configuration support
- **Gemini 2.0 Flash**: Google's latest AI model for natural language processing
- **SerperDev**: Web search and research capabilities
- **Website Search Tool**: RAG-enabled web content analysis
- **ChromaDB**: Vector database for RAG functionality
- **Gradio**: Web application framework for user interaction

## 📋 Prerequisites

- Python 3.12 or higher
- Access to Google Gemini API
- SerperDev API key for web search functionality
- Internet connection for web research capabilities

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd crew_agents
   ```

2. **Install dependencies using uv (recommended)**
   ```bash
   uv sync
   ```

   **Alternative: Using pip**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```env
   GOOGLE_API_KEY=your_gemini_api_key_here
   SERPER_API_KEY=your_serperdev_api_key_here
   ```

## 🔧 Configuration

### YAML-Based Configuration System

The project also uses a declarative YAML configuration system that separates agent and task definitions from the implementation code.

#### **Agents Configuration** (`config/agents.yaml`)
```yaml
research_agent:
  llm: gemini/gemini-2.0-flash
  role: >
      A Senior research specialist.
  goal: >
    Research interesting 4-5 facts about the topic: {topic}
  backstory: >
    You are a highly skilled research assistant that can research the web and provide the factual data

writer_agent:
  llm: gemini/gemini-2.0-flash
  role: >
    A creative writer.
  goal: >
    Write a 250 words blog using the research on {topic} and must be a casual tone
  backstory: >
    You are a highly skilled writer assistant that can write a blog post about the topic
```

#### **Tasks Configuration** (`config/tasks.yaml`)
```yaml
research_task:
  description: >
    Research interesting 4-5 facts about the topic: {topic}
  expected_output: >
    A bullet point list of 4-5 facts about the topic

writer_task:
  description: >
    Write a 250 words blog using the research on {topic} and must be a casual tone
  expected_output: >
    Blog post
```

### API Keys Setup
- **Google Gemini**: Get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
- **SerperDev**: Sign up at [SerperDev](https://serper.dev/) for web search capabilities

### Model Configuration
The system uses Gemini 2.0 Flash with the following settings:
- Temperature: 0.7 (balanced creativity and consistency)
- Streaming: Enabled for real-time output
- Context-aware processing

## 📖 Usage Examples

### 1. Blog Generation

#### **YAML-Based Configuration (Recommended)**
Use the new declarative configuration system:

```bash
python agent_yaml.py
```

**Features**:
- Clean separation of concerns
- Easy to modify agents and tasks
- No code changes needed for configuration updates
- Uses `@CrewBase`, `@agent`, `@task`, and `@crew` decorators

**Custom Topic**: Modify the topic in the main section:
```python
response = crew.blog_crew().kickoff(inputs={"topic": "Your custom topic here"})
```

#### **Legacy Command Line Interface**
Run the original blog generation system:

```bash
python BlogsAgent/blogs_agent.py
```

**Default Topic**: "How Agriculture can be changed by AGI"

**Custom Topic**: Modify line 64 in `blogs_agent.py`:
```python
response = crew.kickoff(inputs={"topic": "Your custom topic here"})
```

#### **Web Interface (Gradio App)**
Launch the beautiful web interface:

```bash
python gradio_app/app.py
```

**Features**:
- User-friendly web interface
- Real-time progress tracking
- Beautiful markdown output
- Example topics for inspiration
- Responsive design

**Access**: Open your browser and go to `http://localhost:7860`

**Output**: A well-researched, 250-word blog post with:
- Engaging hook
- Introduction paragraph
- Body content with researched facts
- Conclusion
- Call-to-action

### 2. Email Enhancement

Run the email optimization system:

```bash
python emailAgent/email_agent.py
```

**Features**:
- Professional tone conversion
- Jargon expansion (AI → Artificial Intelligence)
- Gen-Z term modernization
- Enhanced persuasiveness

### 3. Advanced Email Tools

For enhanced email processing with custom tools:

```bash
python emailAgent/agent_tool.py
```

**Custom Tools**:
- Jargon replacement tool
- Professional language enhancement
- Context-aware improvements

## 🏗️ Project Structure

```
crew_agents/
├── agent_yaml.py           # Main YAML-based configuration system (NEW)
├── main.py                 # Entry point (placeholder)
├── pyproject.toml         # Project configuration and dependencies
├── requirements.txt        # Python dependencies
├── uv.lock                # UV dependency lock file
├── config/                # Configuration directory (NEW)
│   ├── agents.yaml        # Agent definitions in YAML format
│   └── tasks.yaml         # Task definitions in YAML format
├── BlogsAgent/            # Blog-related components
│   └── blogs_agent.py     # Legacy blog generation system
├── gradio_app/            # Web interface module
│   └── app.py             # Gradio web application
├── emailAgent/            # Email enhancement module
│   ├── email_agent.py     # Basic email optimization
│   └── agent_tool.py      # Advanced email tools
├── db/                    # Database storage (Chroma vector DB)
│   └── chroma.sqlite3     # Vector database file
└── README.md              # This file
```

## 🔍 How It Works

### YAML-Based Configuration System
1. **Configuration Loading**: CrewAI automatically loads agent and task configurations from YAML files
2. **Decorator Pattern**: Uses `@CrewBase`, `@agent`, `@task`, and `@crew` decorators for clean code organization
3. **Dynamic Agent Creation**: Agents are created based on YAML configurations at runtime
4. **Separation of Concerns**: Configuration changes don't require code modifications

### Blog Generation Process
1. **Research Phase**: Research Specialist Agent searches the web for relevant facts
2. **Content Creation**: Creative Writer Agent crafts engaging blog content
3. **Quality Assurance**: Structured format with hook, body, and conclusion
4. **Output**: Professional blog post ready for publication

### Email Enhancement Process
1. **Input Analysis**: Raw email content analysis
2. **Language Processing**: Jargon expansion and tone adjustment
3. **Professional Refinement**: Enhanced communication style
4. **Output**: Polished, professional email

## 🎯 Use Cases

- **Content Marketing**: Automated blog creation for websites
- **Research Papers**: Fact-finding and content generation
- **Professional Communication**: Email optimization for business
- **Educational Content**: Research-based learning materials
- **SEO Content**: Web-optimized articles with current information
- **RAG Applications**: Vector database storage for web content retrieval

## 🚧 Future Enhancements

- [x] YAML-based configuration system ✅
- [x] Gradio web interface for user interaction ✅
- [x] ChromaDB integration for RAG functionality ✅
- [ ] Additional agent types (Editor, SEO Specialist, etc.)
- [ ] Content scheduling and publishing automation
- [ ] Multi-language support
- [ ] Advanced content analytics
- [ ] Integration with CMS platforms
- [ ] Email agent web interface
- [ ] Content export options (PDF, Word, etc.)
- [ ] Configuration validation and error handling
- [ ] Multiple configuration profiles (dev, staging, prod)

## 🔧 Development

### Adding New Agents
1. **Update `config/agents.yaml`** with new agent definition
2. **Add agent method** in your crew class with `@agent` decorator
3. **No code changes needed** for configuration updates

### Adding New Tasks
1. **Update `config/tasks.yaml`** with new task definition
2. **Add task method** in your crew class with `@task` decorator
3. **Link tasks** in the `@crew` method

### Configuration Best Practices
- Use descriptive names for agents and tasks
- Keep configurations focused and single-purpose
- Use YAML multi-line syntax (`>`) for long text
- Reference variables using `{variable_name}` syntax

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [CrewAI](https://github.com/joaomdmoura/crewAI) for the multi-agent framework
- [Google Gemini](https://ai.google.dev/) for advanced language models
- [SerperDev](https://serper.dev/) for web search capabilities
- [ChromaDB](https://www.trychroma.com/) for vector database functionality

## 📞 Support

For questions, issues, or contributions:
- Open an issue on Gitlab
- Check the CrewAI documentation
- Review the project structure and examples

---

**Built with ❤️ using CrewAI and modern AI technologies**


---

Maintainer: [Md Ejaj Mahmud](https://github.com/ejajmahmud).