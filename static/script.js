let config = {
    minAttendance: 80,
    totalClasses: 50,
    maxQuiz: 20,
    maxAssignment: 20,
    maxMid: 30,
    maxFinal: 100
};

function goToPrediction() {
    config.minAttendance = parseFloat(document.getElementById('minAttendance').value);
    config.totalClasses = parseFloat(document.getElementById('totalClasses').value);
    config.maxQuiz = parseFloat(document.getElementById('maxQuiz').value);
    config.maxAssignment = parseFloat(document.getElementById('maxAssignment').value);
    config.maxMid = parseFloat(document.getElementById('maxMid').value);
    config.maxFinal = parseFloat(document.getElementById('maxFinal').value);

    document.getElementById('setupStage').style.display = 'none';
    document.getElementById('predictStage').style.display = 'block';
}

function goToSetup() {
    document.getElementById('setupStage').style.display = 'block';
    document.getElementById('predictStage').style.display = 'none';
}

function updateAttendanceBadge() {
    const attended = parseFloat(document.getElementById('classesAttended').value) || 0;
    const percentage = (attended / config.totalClasses) * 100;
    const badge = document.getElementById('attendanceBadge');
    
    if (attended > 0) {
        badge.style.display = 'inline-block';
        badge.innerText = `Calculated Attendance: ${percentage.toFixed(1)}%`;
        badge.className = percentage >= config.minAttendance ? 'badge-success' : 'badge-danger';
    } else {
        badge.style.display = 'none';
    }
    validateAll();
}

function validateAll() {
    const attended = parseFloat(document.getElementById('classesAttended').value);
    const quiz = parseFloat(document.getElementById('quizScore').value);
    const assignment = parseFloat(document.getElementById('assignmentScore').value);
    const mid = parseFloat(document.getElementById('midScore').value);
    
    let isValid = true;

    // Helper to validate individual fields
    const check = (val, max, errorId, label) => {
        const errorEl = document.getElementById(errorId);
        if (isNaN(val)) return false;
        if (val < 0 || val > max) {
            errorEl.innerText = `${label} must be between 0 and ${max}`;
            errorEl.style.display = 'block';
            return false;
        }
        errorEl.style.display = 'none';
        return true;
    };

    const qValid = check(quiz, config.maxQuiz, 'quizError', 'Quiz');
    const aValid = check(assignment, config.maxAssignment, 'assignmentError', 'Assignment');
    const mValid = check(mid, config.maxMid, 'midError', 'Mid Exam');
    const attValid = check(attended, config.totalClasses, 'attendanceError', 'Classes Attended');

    isValid = qValid && aValid && mValid && attValid;

    const btn = document.getElementById('predictBtn');
    btn.style.display = 'flex'; // Always visible
    btn.disabled = !isValid;    // Only enabled if valid
}

async function predict() {
    const btn = document.getElementById('predictBtn');
    const icon = document.getElementById('predictIcon');
    const loader = document.getElementById('predictLoader');
    const resultCard = document.getElementById('resultCard');
    
    // UI state
    btn.disabled = true;
    icon.style.display = 'none';
    loader.style.display = 'block';
    resultCard.style.display = 'none';

    const attendance = (parseFloat(document.getElementById('classesAttended').value) / config.totalClasses) * 100;
    
    const data = {
        gender: document.getElementById('gender').value,
        age: document.getElementById('age').value,
        attendance: attendance,
        quiz: document.getElementById('quizScore').value,
        assignment: document.getElementById('assignmentScore').value,
        mid: document.getElementById('midScore').value
    };

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (result.status === 'success') {
            document.getElementById('predictedScore').innerText = result.prediction;
            const level = document.getElementById('performanceLevel');
            
            if (result.prediction >= 85) {
                level.innerText = "Excellent Performance! High probability of A.";
                level.style.color = "#10b981";
            } else if (result.prediction >= 70) {
                level.innerText = "Good performance. Maintain current study habits.";
                level.style.color = "#6366f1";
            } else if (result.prediction >= 50) {
                level.innerText = "Satisfactory. Suggest increasing focus on weak areas.";
                level.style.color = "#f59e0b";
            } else {
                level.innerText = "Risk Alert! Early intervention recommended.";
                level.style.color = "#ef4444";
            }
            
            resultCard.style.display = 'block';
            resultCard.scrollIntoView({ behavior: 'smooth', block: 'center' });
        } else {
            alert("Error: " + result.error);
        }
    } catch (err) {
        alert("Connection failed. Please ensure the backend server is running.");
    } finally {
        btn.disabled = false;
        icon.style.display = 'block';
        loader.style.display = 'none';
    }
}
