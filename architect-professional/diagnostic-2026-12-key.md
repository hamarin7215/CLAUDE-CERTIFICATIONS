# 新版診断・解答
根拠: [公式ガイド §5](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf)。IDは独自の[対応表](objectives-2026-12.md)。全問1点。確信度も別途記録する。独立レビュー未実施。
 
| 問 | 正解 | 技能 | 根拠と誤答の違い |
| --- | --- | --- | --- |
| 1 | B | D1.4 | 独立処理を並列にし、依存関係と部分復旧を両立。Aは並列性と保存、Cは依存性、Dは失敗時制御と保存を満たさない。 |
| 2 | C | D2.4/5 | 安定部分をprefixにして再利用。Aは固定/可変の条件を逆転、B/Dは全文必須を満たさない。 |
| 3 | A | D3.6 | IDで各呼び出しと結果を対応させる。B/Cは結果欠落または役割誤り、Dは順序違反。 |
| 4 | D | D4.3/4 | 順序・冗長さの偏りと試行変動を同時に評価。A/Bは偏りや変動が残り、Cは比較構成を変更する。 |
| 5 | B | D5.2 | 禁止行為は実行側で強制し、正当な検索は維持。Aは確率的指示のみ、Cは業務停止、Dは事後検知。 |
| 6 | C | D6.2 | 比較・制約・残余リスクを明示。A/Bは判断材料不足、Dは根拠のない約束。 |
| 7 | A | D7.1/2 | 共通配布と中央の強制制御、局所規約を分離。Bは強制なし、Cは権限過大、Dはチーム裁量を満たさない。 |

仕様参照:
- Q3 [Parallel tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use)
- Q5 [Handle tool calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls)
- Q7 [Claude Code settings](https://code.claude.com/docs/en/settings)
