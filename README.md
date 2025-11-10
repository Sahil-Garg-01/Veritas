# News vs Facts Verification System# News vs Facts Verification System



A multi-agent system that verifies news claims by researching facts and comparing them to draw evidence-based conclusions.A multi-agent system that verifies news claims by researching facts and comparing them to draw evidence-based conclusions.



## Project Structure## Project Structure



``````

CrewAI/CrewAI/

├── main.py              # Entry point├── main.py              # Entry point

├── crew.py              # Crew configuration├── crew.py              # Crew configuration

├── agents.py            # 3 agents: Reader, Researcher, Analyzer├── agents.py            # 3 agents: Reader, Researcher, Analyzer

├── tasks.py             # 3 tasks: Read, Search, Analyze├── tasks.py             # 3 tasks: Read, Search, Analyze

├── news.txt             # Input: News to verify├── news.txt             # Input: News to verify

├── requirements.txt     # Dependencies├── requirements.txt     # Dependencies

├── tools/├── tools/

│   ├── file_tools.py    # File reading│   ├── file_tools.py    # File reading

│   └── web_search.py    # Web search│   └── web_search.py    # Web search

└── verdict_*.md         # Output: Markdown verdict files└── verdict_*.md         # Output: Markdown verdict files

``````



## Flow## Flow



1. **Read News** - Extract claims from news.txt1. **Read News** - Extract claims from news.txt

2. **Research Facts** - Search web for verified information2. **Research Facts** - Search web for verified information

3. **Analyze & Conclude** - Compare claims with facts, generate markdown verdict3. **Analyze & Conclude** - Compare claims with facts, generate markdown verdict



## Setup## Setup



```bash```bash

pip install -r requirements.txtpip install -r requirements.txt

ollama run mistralollama run mistral

python main.pypython main.py

``````



## Output## Output



Generates `verdict_[timestamp].md` with detailed analysis and final verdict.Generates `verdict_[timestamp].md` with detailed analysis and final verdict.



## Architecture## Architecture



### Multi-Agent System (3 Agents)### Multi-Agent System (3 Agents)



1. **News Reader** - Extracts main claims from news articles1. **News Reader** - Extracts main claims from news articles

2. **Fact Researcher** - Searches web for factual information2. **Fact Researcher** - Searches web for factual information

3. **Verdict Analyzer** - Compares claims with facts and provides conclusion3. **Verdict Analyzer** - Compares claims with facts and provides conclusion



### Tools (2 Tools)### Tools (2 Tools)



1. **File Reader** - Reads news.txt content1. **File Reader** - Reads news.txt content

2. **Web Search** - Searches for facts online2. **Web Search** - Searches for facts online



## Features## Features



- **Local LLM** - Uses Ollama/Mistral for free, private execution- **Local LLM** - Uses Ollama/Mistral for free, private execution

- **Sequential Process** - Clean, predictable task execution- **Sequential Process** - Clean, predictable task execution

- **Markdown Output** - Professional verdict reports- **Markdown Output** - Professional verdict reports

- **Minimal Dependencies** - Only essential packages- **Minimal Dependencies** - Only essential packages

- **No API Costs** - Completely free to run- **No API Costs** - Completely free to run



## Use Cases## Use Cases



- **News Verification** - Check claims against facts- **News Verification** - Check claims against facts

- **Fact-Checking** - Research and validate information- **Fact-Checking** - Research and validate information

- **Critical Analysis** - Evaluate information accuracy- **Critical Analysis** - Evaluate information accuracy



**Built with CrewAI and Ollama****Built with CrewAI and Ollama**


│   ├── file_tools.py    # File reading

│   └── web_search.py    # Web search## Architecture

└── verdict_*.md         # Output: Markdown verdict files

```### Multi-Agent System (4 Agents)



## Flow1. **Evolution Manager** (Hierarchical Leader)

   - Orchestrates the entire genetic algorithm

1. **Read News** - Extract claims from news.txt   - Delegates tasks to worker agents

2. **Research Facts** - Search web for verified information   - Maintains evolution strategy

3. **Analyze & Conclude** - Compare claims with facts, generate markdown verdict   - Makes selection decisions



## Setup2. **Prompt Mutator** (Creative Generator)

   - Generates diverse mutations using advanced techniques

```bash   - Applies few-shot learning, chain-of-thought, role-playing

pip install -r requirements.txt   - Explores the solution space creatively

ollama run mistral

python main.py3. **Fitness Evaluator** (Comprehensive Evaluator)

```   - Validates prompt quality (structure, clarity, specificity)

   - Tests prompts against real LLM APIs

## Output   - Calculates comprehensive fitness scores (0-10)

   - Analyzes multiple quality dimensions in one unified step

Generates `verdict_[timestamp].md` with detailed analysis and final verdict.

4. **Evolution Analyzer** (Strategic Advisor)
   - Identifies fittest prompts
   - Detects patterns and trends
   - Recommends optimization strategies

### Streamlined Tools (3 Tools)

1. **user_input_tool** - Reads the optimization goal
2. **prompt_optimizer_tool** - Unified tool for validation, testing, and scoring
3. **history_tracker_tool** - Tracks evolution history

---

## Project Structure

```
CrewAI/
├── main.py                      # Main execution script
├── crew.py                      # Crew configuration
├── agents.py                    # Agent definitions
├── tasks.py                     # Task definitions
├── user_input.txt               # Input: Optimization goal
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variables template
├── evolution_history.json       # Generated: Evolution history
├── evolution_report_*.json      # Generated: Final reports
│
├── config/
│   ├── agents.yaml             # Agent configurations
│   └── tasks.yaml              # Task configurations
│
└── tools/
    ├── file_tools.py           # File reading tool
    ├── prompt_optimizer.py     # Unified evaluation tool (validation + testing + scoring)
    └── history_tracker.py      # Evolution history tracker
```

---

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

Create a `.env` file (copy from `.env.example`):

```bash
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL_NAME=gpt-4-0125-preview
```

### 3. Customize Goal (Optional)

Edit `user_input.txt` to define your prompt optimization objective.

### 4. Run the System

```bash
python main.py
```

---

## 💡 How It Works

### Genetic Algorithm Flow

```
INITIALIZATION
└─> Read goal from user_input.txt
└─> Create base prompt

GENERATION LOOP (5 iterations)
├─> MUTATION: Generate 3 diverse mutations
├─> EVALUATION: Unified step (validate + test + score)
├─> ANALYSIS: Identify fittest prompt
├─> TRACKING: Log generation history
└─> SELECTION: Best becomes parent for next generation

FINALIZATION
└─> Compile comprehensive report
└─> Save evolution history
```

### Key Features

- **Real LLM Testing** - Tests against actual OpenAI API  
- **Unified Evaluation** - Validation, testing, and scoring in one efficient step  
- **Comprehensive Metrics** - Multi-dimensional scoring  
- **Evolution History** - Complete audit trail  
- **Strategic Analysis** - Pattern detection & recommendations  
- **Hierarchical Process** - Manager-worker architecture  
- **Memory & Caching** - Efficient execution  
- **Streamlined Tools** - Reduced redundancy, maintained power  

---

## Output Files

### 1. `evolution_history.json`
Complete generation-by-generation history with:
- All prompts tested
- Fitness scores
- Improvements per generation
- Timestamps

### 2. `evolution_report_[timestamp].json`
Final execution report with:
- Best evolved prompt
- Performance metrics
- Execution metadata
- Configuration used

---

## Advanced Techniques Used

### Prompt Engineering Strategies
- **Few-shot learning**: Example-based prompting
- **Chain-of-thought**: Step-by-step reasoning
- **Role-playing**: Persona-based approaches
- **Context injection**: Rich framing
- **Format specification**: Structured outputs

### Optimization Techniques
- **Genetic algorithm**: Mutation-selection-evolution
- **Fitness evaluation**: Multi-criteria scoring
- **Diversity maintenance**: Preventing premature convergence
- **Exploration vs. Exploitation**: Balanced strategy

---

## Configuration Options

Edit `main.py` to customize:

```python
inputs = {
    'user_input_file': 'user_input.txt',
    'num_generations': 5,              # Number of evolution cycles
    'mutations_per_generation': 3      # Prompts per generation
}
```

---

## Use Cases

- **Prompt Engineering**: Optimize prompts for specific tasks
- **AI Research**: Study prompt evolution patterns
- **Quality Assurance**: Validate prompt effectiveness
- **Benchmarking**: Compare prompt strategies
- **Education**: Learn prompt engineering techniques

---

## Why This Solution Stands Out

### Complexity & Robustness
1. **4 specialized agents** with distinct, sophisticated roles
2. **Real LLM testing** (not simulated)
3. **Unified evaluation** (efficient single-step validation + testing + scoring)
4. **Comprehensive metrics** (6+ scoring dimensions)
5. **Complete traceability** (full history tracking)
6. **Streamlined architecture** (reduced redundancy while maintaining power)

### Advanced Architecture
- Hierarchical process with true delegation
- Iterative evolution loops (not just sequential)
- Strategic analysis and recommendations
- Data-driven decision making
- Optimized tool usage (3 focused tools instead of 5 redundant ones)

### Production-Ready
- Error handling and validation
- Detailed logging and reporting
- Configurable parameters
- Clean code structure
- Comprehensive documentation

---

## License

This project is open-source and available for educational and commercial use.

---

## Contributing

Contributions welcome! Areas for enhancement:
- Additional mutation strategies
- Alternative scoring algorithms
- Multi-objective optimization
- Parallel generation testing
- Web UI dashboard

---

## Support

For questions or issues, please create an issue in the repository.

---

**Built with CrewAI**
#   V e r i t a s  
 