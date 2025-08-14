// app/static/js/notes.js
// 목적: 1단계 Notes CRUD 화면의 프론트 스크립트. fetch를 사용해 AJAX 통신 수행.

const $list = document.getElementById('notes');
const $form = document.getElementById('noteForm');
const $title = document.getElementById('title');
const $content = document.getElementById('content');

async function loadNotes(){
  const res = await fetch('/api/notes');
  const data = await res.json();
  $list.innerHTML = '';
  for(const n of data){
    const li = document.createElement('li');
    li.innerHTML = `<div><strong>${escapeHtml(n.title)}</strong><br>${escapeHtml(n.content)}</div>
      <div class="actions">
        <button data-id="${n.id}" class="edit">수정</button>
        <button data-id="${n.id}" class="del">삭제</button>
      </div>`;
    $list.appendChild(li);
  }
}

$form.addEventListener('submit', async (e)=>{
  e.preventDefault();
  await fetch('/api/notes', {
    method:'POST',
    headers:{'Content-Type':'application/json'},
    body: JSON.stringify({title:$title.value, content:$content.value})
  });
  $title.value = ''; $content.value = '';
  loadNotes();
});

$list.addEventListener('click', async (e)=>{
  const id = e.target.dataset.id;
  if(!id) return;
  if(e.target.classList.contains('del')){
    await fetch(`/api/notes/${id}`, {method:'DELETE'});
    return loadNotes();
  }
  if(e.target.classList.contains('edit')){
    const newTitle = prompt('새 제목?');
    const newContent = prompt('새 내용?');
    if(newTitle || newContent){
      await fetch(`/api/notes/${id}`, {method:'PUT',
        headers:{'Content-Type':'application/json'},
        body: JSON.stringify({
          ...(newTitle?{title:newTitle}:{}) ,
          ...(newContent?{content:newContent}:{})})
      });
      loadNotes();
    }
  }
});

function escapeHtml(s){
  return s.replace(/[&<>"']/g, m => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]));
}

loadNotes();
