// Chronicler Bridge v0.6.0 - content.js - SO LOCAL
// Le URL, lado direito/esquerdo, canal voz/teclado, manda para API local.
// Nao manda nada para nuvem, so para http://127.0.0.1:8765
(function(){
  function plataformaPorLink(url){
    if(url.includes("perplexity.ai")) return {persona:"Dino", plataforma:"Perplexity"};
    if(url.includes("deepseek")) return {persona:"Dino", plataforma:"DeepSeek"};
    if(url.includes("claude")) return {persona:"Cláudio", plataforma:"Claude"};
    if(url.includes("chatgpt")||url.includes("openai")) return {persona:"ChatGPT", plataforma:"ChatGPT"};
    if(url.includes("meta.ai")) return {persona:"Montes", plataforma:"Meta AI"};
    if(url.includes("gemini")) return {persona:"Ava", plataforma:"Gemini"};
    return {persona:"desconhecido", plataforma:"desconhecido"};
  }
  function enviar(texto, lado, canal){
    const info = plataformaPorLink(location.href);
    fetch("http://127.0.0.1:8765/capture", {
      method:"POST",
      headers:{"Content-Type":"application/json"},
      body: JSON.stringify({texto, persona:info.persona, plataforma:info.plataforma, modo:"Web", lado, canal, link:location.href, autor: lado==="direito"?"usuario":"assistente", origem:"extensao"})
    }).catch(()=>{});
  }
  // Exemplo: observar mensagens novas na tela e enviar.
  // Cada site tem classes diferentes. Este e o esqueleto: adapte o seletor por site.
  // Para v0.6.0, o usuario pode usar o botao da extensao para enviar o texto selecionado.
  document.addEventListener("mouseup", ()=>{
    const sel = window.getSelection()?.toString()?.trim();
    if(sel && sel.length>2){
      // Selecao manual: considera como lado direito (usuario) por padrao, usuario confirma na popup depois
      // Para nao duplicar, so envia se o usuario clicar na extensao - aqui so loga
      console.log("[Chronicler] texto selecionado:", sel.slice(0,80));
    }
  });
  // Detecta microfone: se o usuario clicar em botao com aria-label microfone, marca proxima mensagem como voz
  let proximaVoz = false;
  document.addEventListener("click", (e)=>{
    const t = e.target.closest("button");
    if(t && /microfone|mic|voice|falar/i.test((t.getAttribute("aria-label")||"")+" "+(t.textContent||""))){
      proximaVoz = true;
      console.log("[Chronicler] microfone clicado, proxima mensagem = voz");
    }
  });
  window.__chroniclerEnviar = function(texto, lado){
    enviar(texto, lado, proximaVoz?"voz":"teclado");
    proximaVoz=false;
  };
})();