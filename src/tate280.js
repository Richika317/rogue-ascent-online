/* ===== v280 スマホのたて画面：HPの枠を上へ（足元と、地面の敵がかくれていた） ===== */
{const s=document.createElement('style');s.textContent=`@media (max-width:560px) and (min-height:521px){
.tch #stbox{bottom:auto!important;top:112px!important;left:auto!important;right:6px!important;transform:none!important;width:calc(100vw - 138px)!important;box-sizing:border-box}
.tch #pad .dp,.tch #pad .bt{bottom:98px!important}
.tch #chat:not(.min){top:196px!important}
.tch #jbulb{left:200px!important;width:44px!important;height:44px!important}
.tch #bufs{top:286px!important}.tch #qal{top:196px!important}.tch #slog{bottom:310px!important}
}`;document.body.append(s)}
