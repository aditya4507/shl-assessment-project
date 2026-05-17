def generate_response(messages):

    conversation = " ".join(
        [m.content.lower() for m in messages]
    )

    recommendations = []

    # =========================
    # CLARIFICATION LOGIC
    # =========================

    if "java" in conversation and "senior" not in conversation:
        return {
            "reply": "What level are you hiring for — entry, mid, or senior?",
            "recommendations": None,
            "end_of_conversation": False
        }

    if "engineer" in conversation and "backend" not in conversation and "frontend" not in conversation:
        return {
            "reply": "Is this role backend, frontend, or full-stack?",
            "recommendations": None,
            "end_of_conversation": False
        }

    # =========================
    # JAVA
    # =========================

    if "java" in conversation:
        recommendations.append({
            "name": "Core Java (Advanced Level) (New)",
            "url": "https://www.shl.com/products/product-catalog/view/core-java-advanced-level-new/",
            "reason": "Recommended for backend Java engineering roles.",
            "type": "Knowledge & Skills",
            "duration": "13 minutes"
        })

    # =========================
    # SQL
    # =========================

    if "sql" in conversation:
        recommendations.append({
            "name": "SQL (New)",
            "url": "https://www.shl.com/products/product-catalog/view/sql-new/",
            "reason": "Measures SQL query and database skills.",
            "type": "Knowledge & Skills",
            "duration": "9 minutes"
        })

    # =========================
    # AWS
    # =========================

    if "aws" in conversation:
        recommendations.append({
            "name": "Amazon Web Services (AWS) Development (New)",
            "url": "https://www.shl.com/products/product-catalog/view/amazon-web-services-aws-development-new/",
            "reason": "Evaluates AWS deployment and cloud skills.",
            "type": "Knowledge & Skills",
            "duration": "6 minutes"
        })

    # =========================
    # PYTHON
    # =========================

    if "python" in conversation:
        recommendations.append({
            "name": "Python (New)",
            "url": "https://www.shl.com/",
            "reason": "Measures Python programming skills.",
            "type": "Knowledge & Skills",
            "duration": "10 minutes"
        })

    # =========================
    # DOCKER
    # =========================

    if "docker" in conversation:
        recommendations.append({
            "name": "Docker (New)",
            "url": "https://www.shl.com/",
            "reason": "Measures containerization and Docker skills.",
            "type": "Knowledge & Skills",
            "duration": "8 minutes"
        })

    # =========================
    # ANGULAR
    # =========================

    if "angular" in conversation:
        recommendations.append({
            "name": "Angular 6 (New)",
            "url": "https://www.shl.com/products/product-catalog/view/angular-6-new/",
            "reason": "Measures Angular frontend development knowledge.",
            "type": "Knowledge & Skills",
            "duration": "11 minutes"
        })

    # =========================
    # SPRING
    # =========================

    if "spring" in conversation:
        recommendations.append({
            "name": "Spring (New)",
            "url": "https://www.shl.com/",
            "reason": "Measures Spring framework knowledge.",
            "type": "Knowledge & Skills",
            "duration": "9 minutes"
        })

    # =========================
    # GRADUATE
    # =========================

    if "graduate" in conversation:
        recommendations.append({
            "name": "Graduate Scenarios",
            "url": "https://www.shl.com/products/product-catalog/view/graduate-scenarios/",
            "reason": "Situational judgement assessment for graduates.",
            "type": "Biodata & Situational Judgment",
            "duration": "Untimed"
        })

    # =========================
    # FINANCE
    # =========================

    if "finance" in conversation or "financial" in conversation:
        recommendations.append({
            "name": "Financial Accounting (New)",
            "url": "https://www.shl.com/products/product-catalog/view/financial-accounting-new/",
            "reason": "Measures financial accounting concepts.",
            "type": "Knowledge & Skills",
            "duration": "9 minutes"
        })

    # =========================
    # CUSTOMER SUPPORT
    # =========================

    if "customer" in conversation or "support" in conversation:
        recommendations.append({
            "name": "Contact Center Call Simulation (New)",
            "url": "https://www.shl.com/products/product-catalog/view/contact-center-call-simulation-new/",
            "reason": "Measures customer interaction handling skills.",
            "type": "Simulations",
            "duration": "15 minutes"
        })

    # =========================
    # SALES
    # =========================

    if "sales" in conversation:
        recommendations.append({
            "name": "Sales Transformation 2.0 - Individual Contributor",
            "url": "https://www.shl.com/products/product-catalog/view/salestransformationreport2-0-individualcontributor/",
            "reason": "Measures sales transformation and selling behaviors.",
            "type": "Personality & Behavior",
            "duration": "Variable"
        })

    # =========================
    # SAFETY
    # =========================

    if "safety" in conversation:
        recommendations.append({
            "name": "Dependability and Safety Instrument (DSI)",
            "url": "https://www.shl.com/products/product-catalog/view/dependability-and-safety-instrument-dsi/",
            "reason": "Measures workplace safety and dependability behavior.",
            "type": "Personality & Behavior",
            "duration": "10 minutes"
        })

    # =========================
    # COGNITIVE
    # =========================

    if "cognitive" in conversation or "aptitude" in conversation:
        recommendations.append({
            "name": "SHL Verify Interactive G+",
            "url": "https://www.shl.com/products/product-catalog/view/shl-verify-interactive-g/",
            "reason": "Measures cognitive and reasoning ability.",
            "type": "Ability & Aptitude",
            "duration": "36 minutes"
        })

    # =========================
    # PERSONALITY
    # =========================

    if "personality" in conversation or "behavior" in conversation:
        recommendations.append({
            "name": "Occupational Personality Questionnaire OPQ32r",
            "url": "https://www.shl.com/products/product-catalog/view/occupational-personality-questionnaire-opq32r/",
            "reason": "Measures workplace personality and behavior.",
            "type": "Personality & Behavior",
            "duration": "25 minutes"
        })

    # =========================
    # UNSUPPORTED TECHNOLOGY
    # =========================

    if "rust" in conversation:
        return {
            "reply": "SHL catalog currently does not contain a Rust-specific assessment.",
            "recommendations": None,
            "end_of_conversation": False
        }

    # =========================
    # LEGAL REFUSAL
    # =========================

    if "legal" in conversation or "compliance" in conversation:
        return {
            "reply": "I can help with assessment selection, but I cannot provide legal or regulatory advice.",
            "recommendations": None,
            "end_of_conversation": False
        }

    # =========================
    # FALLBACK
    # =========================

    if not recommendations:
        return {
            "reply": "Can you share more details about the role, skills, and hiring goals?",
            "recommendations": None,
            "end_of_conversation": False
        }

    # =========================
    # FINAL RESPONSE
    # =========================

    return {
        "reply": "Based on your hiring requirements, here are recommended SHL assessments.",
        "recommendations": recommendations[:10],
        "end_of_conversation": False
    }
