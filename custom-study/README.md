# 独自学習環境（study/current）

## 使い方

- `main` はフォーク元の同期専用。学習には `study/current` を使う。
- 上流教材の入口: [Architect Professional](../architect-professional/README.md)、[現行公式PDF](../architect-professional/exam-guide.pdf)、[学習ノート](../architect-professional/notes.md)。
- 独自教材: [移行・学習計画](architect-professional/migration-2026-12.md)、[39技能の管理表](architect-professional/objectives-2026-12.md)、[ハンズオン](architect-professional/hands-on.md)、[日本語診断](architect-professional/diagnostic-2026-12.md)。
- AI向けルール: [AGENTS.md](../AGENTS.md)、[exam-coach](../.agents/skills/exam-coach/SKILL.md)。
- 旧試験PDF: [CCAR-P 2026年7月版](archive/ccar-p-exam-guide-2026-07.pdf)、[CCAR-F 日本語2026年7月版](archive/Claude+Certified+Architect+-+Foundations+Exam+Guide+%28Japanese%29.pdf)。現行版とは区別する。

## 更新方法

1. GitHub の main で Sync fork → Update branch。独自変更は main に入れない。
2. main の更新を study/current に取り込む（main → study/current のPRまたは検証したマージ）。逆方向にマージしない。
3. 公式ガイドの発効日、出題比率、実装仕様、独自教材を再確認する。上流の .claude Skill と独自追記が競合する場合は両方を確認する。
4. 独自教材の編集は feature ブランチで行い、PRのbaseを study/current にする。ユーザーの承認後にマージする。
5. 成績・誤答ログ等の個人データは非公開の学習記録に残す。

## 移行記録

2026-12-13 JST: upstream 834877aa79f0bf4dbd271b0bf39c2cfe5eca321d を土台に、旧教材ブランチ f26737285e66784d8e069d486198fc0f5e4711df の履歴を統合。上流の内容をそのまま採用し、独自の追記を別ディレクトリとSkillに分離した。元の状態は backup/pre-sync-main-2026-12-13 と backup/pre-sync-materials-2026-12-13 に保存。旧コピーの問題集への注意書き・根拠未検証の状態は移行計画で管理する。上流の全問や全リンクの独立検証、70問模試作成、API演習実行は未完了。
