'use strict';
function getDueFlashcards(questions,reviews={},today=new Date().toISOString().slice(0,10)){return(Array.isArray(questions)?questions:[]).filter(question=>{const review=reviews&&reviews[question.id];return!review||!review.dueDate||review.dueDate<=today})}
export{getDueFlashcards};