function checkAnswer(answer) {

    let result = document.getElementById("result");

    if (answer === "correct") {

        result.innerHTML =
        "Correct! Higher repo rates can increase borrowing costs.";

        result.style.color = "#4ade80";

    }

    else {

        result.innerHTML =
        "Not quite! An increase in repo rate can make borrowing more expensive.";

        result.style.color = "#f87171";

    }

}
function checkNewsAnswer(button) {

    const quiz = button.closest(".news-quiz");

    const correctAnswer = Number(quiz.dataset.correct);

    const selected = quiz.querySelector(
        'input[type="radio"]:checked'
    );

    const feedback = quiz.querySelector(".quiz-feedback");

    const explanation = quiz.querySelector(".quiz-explanation");

    if (!selected) {

        feedback.textContent = "Please select an answer first.";

        feedback.style.color = "#d97706";

        return;
    }

    const selectedAnswer = Number(selected.value);

    if (selectedAnswer === correctAnswer) {

        feedback.textContent = "Correct! Excellent work.";

        feedback.style.color = "green";

    } else {

        feedback.textContent = "Incorrect! Try to understand the concept.";

        feedback.style.color = "red";

    }

    explanation.style.display = "block";

    button.disabled = true;
}
