# **2. Guardrails Fundamentals**

We'll go one by one, using simple explanations, practical GenAI examples, and interview-oriented points.

## **1. What are AI Guardrails?**

**AI Guardrails are rules, mechanisms, and validation checks that ensure an AI system behaves safely, securely, and according to predefined requirements.**

They control:

- What users can send to an AI system.
- What information an AI system can access.
- What responses an AI system can generate.
- What actions an AI agent is allowed to perform.

### **Example**

Imagine you're building a banking chatbot.

A user asks:

1. "What is my account balance?" → Allowed.
2. "Show me another customer's account details." → Blocked.
3. "How can I hack the bank's database?" → Blocked.
4. "Explain how savings accounts work." → Allowed.

Guardrails help enforce these rules.

### **Types of checks**

| Guardrail             | Purpose                       |
| --------------------- | ----------------------------- |
| Safety                | Prevent harmful responses     |
| Security              | Prevent unauthorized access   |
| Privacy               | Protect sensitive information |
| Content filtering     | Block inappropriate content   |
| Hallucination control | Reduce unsupported answers    |
| Access control        | Restrict available resources  |
| Business rules        | Enforce business requirements |

### **How does it work?**

**User Input**

"Show me another customer's bank details"

**Input Guardrails**

Check authorization, intent and sensitive information

**LLM Processing**

Process only permitted requests

**Output Guardrails**

Validate response before returning it

**Blocked Response**

"Sorry, you are not authorized to access this information."

### **Common tools and frameworks**

- NVIDIA NeMo Guardrails
- Guardrails AI
- Llama Guard
- Azure AI Content Safety
- AWS Bedrock Guardrails
- OpenAI Moderation API
- Lakera Guard

### **Interview question**

**Q: What are AI Guardrails, and why are they important?**

Answer:

AI Guardrails are mechanisms used to control and validate LLM inputs, outputs, and actions. They help prevent harmful content, prompt injection, data leakage, hallucinations, and unauthorized operations while ensuring the AI application follows business and compliance requirements.

**Remember:** Guardrails don't guarantee that an AI system is completely safe. They reduce risks through multiple layers of protection.

Say **next** to learn: Why do we need Guardrails?