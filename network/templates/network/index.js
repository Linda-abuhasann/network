// document.addEventListener('DOMContentLoaded', () => {
//     const likeButtons = document.querySelectorAll('.likeBtn');
//     const editButtons = document.querySelectorAll('.editBtn');
//     function savePost(postId, content) {
//         fetch(`/posts/${postId}`, {
//             method: 'PUT',
//             headers: {
//                 'Content-Type': 'application/json'
//             },
//             body: JSON.stringify({ content })
//         });
//     }

//     editButtons.forEach(editBtn => {
//         editBtn.addEventListener('click', () => {

//             const postId = editBtn.dataset.postId;
//             const postDiv = editBtn.closest('.post');
//             const pContent = postDiv.querySelector('.postContent');
//             const originalText = pContent.innerText;

//             const textarea = document.createElement('textarea');
//             textarea.value = originalText;

//             const saveBtn = document.createElement('button');
//             saveBtn.innerText = 'Save';
//             pContent.replaceWith(textarea);
//             editBtn.replaceWith(saveBtn);

//             saveBtn.addEventListener('click', () => {
//                 savePost(postId, textarea.value);

//                 const newContent = document.createElement('p');
//                 newContent.className = 'postContent';
//                 newContent.innerText = textarea.value;

//                 textarea.replaceWith(newContent);
//                 saveBtn.replaceWith(editBtn);
//             });
            

            
//         });
//     });
//     likeButtons.forEach(button => {
//     button.addEventListener('click', () => {

//         fetch(`/posts/${button.dataset.postId}/like`, {
//             method: 'PUT'
//         })
//         .then(response => response.json())
//         .then(data => {
//             const postDiv = button.closest('.post');
//             postDiv.querySelector('.likeCount').innerText = data.likes;
//             button.innerText = data.liked ? 'Unlike' : 'Like';
//         });

//     });
// });
// });