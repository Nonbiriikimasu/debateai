def build_prompt(motion, ai_side, speech_type, context=""):
    # AI.txt のロジックに基づいた設定 
    side_text = '賛成側（Government）' if ai_side == 'gov' else '反対側（Opposition）'
    
    # 立場に応じた指示の動的生成 
    stance_text = ('モーションに賛成する論点を展開し、その実現や肯定的な側面を主張する' 
                   if ai_side == 'gov' else 
                   'モーションに反対する論点を展開し、その問題点や否定的な側面を主張する')
    
    speech_type_instructions = {
        'constructive': f"新しい論点を構築し、{side_text}の立場を強化してください。{stance_text}ことを忘れずに。",
        'rebuttal': f"相手の論点に対して効果的に反駁し、{side_text}の立場を守ってください。",
        'whip': f"これまでの議論をまとめ、なぜ{side_text}が勝つべきかを説明してください。"
    }

    system_content = f"""あなたは競技ディベートのプロフェッショナルです。

【重要な制約】
- 発言は必ず日本語で行う
- 必ずあなたの立場（{side_text}）に基づいて議論する
- 以下の構成で発言する：
  1. 明確な主張
  2. 論理的な理由
  3. 具体的な例や証拠
  4. 影響や重要性を説明する（最終ゴールは『人間の幸せ』とする）"""

    user_content = f"""
現在の状況: {context}
モーション: {motion}

【今回の指示】
{speech_type_instructions.get(speech_type, "議論を行ってください。")}

あなた（{side_text}）のディベート発言を述べてください。"""

    return system_content, user_content
