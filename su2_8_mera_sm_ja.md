# $SU(2)_8$ エンタングルメント繰り込みからの標準模型構造（日本語決定版技術モノグラフ `v1.0.0`）

**著者**: Kent Abe（Independent Researcher, Japan）  
**ORCID**: [0009-0007-3800-2342](https://orcid.org/0009-0007-3800-2342) | **連絡先**: `nerosbay@gmail.com`  
**対応英語版原稿**: `su2_8_mera_sm.tex` / `su2_8_mera_sm.pdf`（全7章・付録A–B・参考文献60件）  
**対応検証コード**: `su2_8_mera_sm.lean`（Lean 4 `v4.36.0` 標準 `Init` 完結・全30主定理・`0 sorry`）および `su2_8_mera_sm.py`（Python 3 標準ライブラリ完結・量子 $6j$ 網羅検証・8変数2ループRGE & 2ループ極質量ソルバー）

---

## 要旨（Abstract）

素粒子物理学の標準模型（SM）は高エネルギー実験と驚異的な精度で一致する一方、ニュートリノ質量・混合を除いても少なくとも19個の連続自由パラメータを外部入力として必要とし、ゲージ群の大域商構造 $/\mathbb{Z}_6$、フェルミオンの3世代構造、3つのゲージ結合定数、ヒッグス二重項の量子数と自己結合、およびフェルミオン質量階層と混合角の起源を説明しない。本研究では、これらの内部代数構造と低エネルギー無次元定数が、算術的に一意決定される単一の離散構造――モジュラーテンソル圏 $SU(2)_8$（レベル $k = 8$、ボンド次元 $\chi = 9 = 3 \times 3$）上に構築された葉層化ストリングネット多スケール・エンタングルメント繰り込みアンザッツ（MERA）テンソルネットワーク――の長波長有効理論として同時に共創発する数理物理学フレームワークを構築する。

先行研究において、荷電レプトンに対する小出（Koide）質量公式の幾何学的極角 $45^\circ$（Foot 1994）と有理位相 $2/9\text{ rad}$（Brannen 2006）、クォークへの有理 Koide 拡張（Kartavtsev 2011; Kleppe 2025）、内部行列代数からの標準模型商群 $/\mathbb{Z}_6$ と非対角ヒッグス接続の導出（Baez & Huerta 2010; Todorov & Dubois-Violette 2018）、紫外（UV）平坦臨界境界条件 $\lambda_H = \beta_{\lambda_H} = 0$（Shaposhnikov & Wetterich 2010）、および Tri-bimaximal-Cabibbo レプトン混合（King 2012）は、それぞれ無関係な文脈で個別に提案されてきた。本論文の中心的な貢献は、これらすべての構造が単一のモジュラー圏 $SU(2)_8$（$k = 8, \chi = 9$）とその粗視化ボンド自己準同型環 $\mathrm{End}(\mathcal{H}_9^{\mathrm{eff}})$ から**調整可能な連続無次元パラメータ 0個**で代数的に共創発することを証明し、さらに7つの外部基準スケール・閾値入力（$M_P, M_Z, v_\mu, m_e, \Delta m_{21}^2, \Delta m_{31}^2$、および5フレーバーハドロン分散積分 $\Delta\alpha_{\mathrm{had}}^{(5)}(M_Z^2)$）のみを固定して、裸の最小プラケット剛性を Levin–Wen ゼロフラックス・モジュラー $S$ 射影演算子の総量子次元二乗 $\mathcal{D}^2(8) = 10(3+\sqrt{5}) \approx 52.3607$ と同一視する単一のUV境界公準のもとで、代表19観測量（表2）をアドホックな適合定数なしに導出・評価することにある。

方法論的厳密性を保証するため、我々は **(I) Lean 4 標準カーネルのみで未証明仮定ゼロ（`0 sorry`）で機械検証された純粋代数定理（全30主定理、`su2_8_mera_sm.lean`）** と、**(II) ストリングネット凝縮および連続体繰り込みマッチングを支配するUV境界公準・構造的アンザッツ（`su2_8_mera_sm.py` による量子 $6j$ 五角形・六角形網羅検証および自己無撞着8変数2ループRGE・2ループ極質量マッチングで数値検証）** を厳格に切り分ける。あわせて次世代実験（Hyper-Kamiokande, DUNE, JUNO, Euclid, LEGEND-1000/nEXO ヌルテスト, HL-LHC, ADMX, XLZD）に対する定量的盲検予言と反証条件、および完全な微視的テンソル縮約への還元に向けた3つの数学的未解決問題を提示する。

---

## 1. 序論と離散 MERA 基盤：$SU(2)_8$（$\chi = 9$）の算術的一意性

### 1.1 パラメータ会計と方法論的二層階層（Layer I / Layer II）

本フレームワークでは、表2に掲げる19個の代表的な無次元比・結合定数・混合角・電弱観測量を評価するにあたり、**調整可能な連続無次元フリーパラメータを一切導入しない**。無次元予言値を物理単位（GeV / meV）へ換算し、ニュートリノ振動の絶対スケールおよび非摂動低エネルギーQCD領域を跨ぐトムソン極限マッチングを行うために用いる外部参照入力は以下の7個のみである：
1. プランク質量 $M_P \equiv G^{-1/2} = 1.220890 \times 10^{19}\text{ GeV}$
2. $Z$ ボソン極質量基準スケール $M_Z = 91.1880\text{ GeV}$
3. フェルミ定数電弱真空期待値 $v_\mu \equiv (\sqrt{2}G_\mu)^{-1/2} = 246.21964\text{ GeV}$
4. 電子極質量 $m_e = 0.51099895\text{ MeV}$
5. 太陽・大気ニュートリノ二乗質量差 $(\Delta m_{21}^2, \Delta m_{31}^2) = (7.41 \times 10^{-5},\, 2.507 \times 10^{-3})\text{ eV}^2$
6. 5フレーバー非摂動ハドロン分散積分 $\Delta\alpha_{\mathrm{had}}^{(5)}(M_Z^2) = 0.02768$

ゼロ閾値（`[0-th]`）基準予言の計算には、トップクォークやヒッグスボソンの実験質量も経験的フィット定数も一切入力されない。また、標準模型の19連続パラメータと表2の代表19観測量を混同しないよう内訳を明記すると、表2の項目1–3（$Q_\ell, Q_d, Q_u$）は項目4–9の6つの世代間質量比から代数的に決まる整合性不変量であり、2つのセクター間絶対湯川スケール（外部入力 $m_e$ で参照される $m_e/v_\mu$、およびRGE内で $y_b \sim y_t/\chi^2$ と置かれ Problem 3 で厳密縮約課題とされる $m_b/v_\mu$）は第一原理導出課題として残されている一方、表2は標準模型の19パラメータの枠外または手で置かれる5つの量――非摂動電弱バイオン凝縮スケール $\Lambda_{EW}$（項目13）、PMNSレプトン混合3角（項目16）、ツリーレベル $\bar{\theta}_{QCD} = 0$（項目19）――を予言している。

さらに本論文は論理階層を以下の2層に厳密に分離する：
- **Layer I（形式検証済み純粋代数定理 ― Lean 4 全30主定理）**: 外部ライブラリ（`Mathlib`）やカスタム公理を一切使わず、Lean 4（`v4.36.0`）標準 `Init` カーネルのみで `0 sorry` 検証された離散骨格の純粋代数定理群。
- **Layer II（凝縮・UV境界公準、構造的アンザッツ、および多ループ数値検証）**: エニオン融合ラベル $\mathcal{H}_9$ から有効内部ファイバー $\mathcal{H}_9^{\mathrm{eff}} \cong \mathcal{V}_C \otimes \mathcal{V}_{EW}$ へのマルチプラケット凝縮写像 $\mathcal{U}_{\mathrm{cond}}$、UVプラケット剛性公準 $\alpha_{\mathrm{bare}}^{-1}(\mu_{UV}) = \mathcal{D}^2(8)$ とカイラル・リボンフレーミング射影 $(0,-3,+3)$ および $\mathbb{Z}_9$ スラブバイオンに基づく **Tier 1（13項目）**、ならびにクォークのカシミール・位相遮蔽・空間射影アンザッツを含む **Tier 2（6項目）**。

### 1.2 UV ルート境界 $Q_0$ と $k = 8$（$\chi = 9 = 3 \times 3$）の算術的一意性

繰り込み深さ $\tau \in \mathbb{Z}_{\ge 0}$ を UV（$\tau = 0$）から IR へ辿る状態生成フローにおいて、UV終端は量子重力のコボルディズム予想（$\Omega_d^{\mathrm{QG}} = 0$）を満たす最小複雑度トポロジカル境界状態 $\lvert Q_0\rangle$ で閉じるとする。1本のネットワークエッジが担う状態空間は $U_q(\mathfrak{su}(2))$（$q = e^{2\pi i/(k+2)}$）の Verlinde 融合ラベル空間
$$\mathcal{H}_\chi = \mathrm{span}\big\{\lvert j\rangle \;\big|\; 2j \in \{0, 1, \dots, k\}\big\}, \qquad \chi = \dim\mathcal{H}_\chi = k + 1$$
である。時空次元・世代数・ゲージ群を事前に仮定せず、$(\chi, k)$ に以下の3条件（**Structural Condition 1.1**: `AdmissibleMERA`）を課す：
1. **二分アイソメトリ分岐下の厳密なランク非対称性（`IsOdd`）**: 共形重み $h_j = j(j+1)/(k+2)$ 順の二分分岐（$\gamma = 2$）において単一ボンド半ランク閾値 $\theta = r/\chi = 1/2$ 上での縮退を排し $\dim\mathcal{H}_{\mathrm{low}} < \dim\mathcal{H}_{\mathrm{high}}$ を満たすため、$\chi$ は奇数（$k$ は偶数）でなければならない。
2. **非自明なテンソル積分解可能性（`IsNontrivialComposite`）**: 凝縮後の有効ボンド空間が2つの非自明な内部セクター $\mathcal{V}_A \otimes \mathcal{V}_B$（$\dim \ge 2$）へ分解するため、$\chi$ は非自明な合成数でなければならない（素数 $\chi = 2,3,5,7,11,13,\dots$ の排除）。
3. **普遍的トポロジカル組紐（`IsFLWUniversal`）**: Freedman–Larsen–Wang（FLW）定理により、$n \ge 4$ 本鎖の組紐表現が稠密とならない $k \in \{1, 2, 4\}$ を除外する。

**定理 1.2（$k = 8, \chi = 9 = 3 \times 3$ の最小一意性と離散ギャップ; Lean 4: `odd_composite_min_without_flw`, `admissible_min_unique`, `admissible_gap_9_to_15`）**:  
すべての自然数 $(k, \chi) \in \mathbb{N}^2$ にわたり、条件1と条件2のみで $\chi \ge 9$ が強制され、最小ボンド次元 $\chi = 9$（レベル $k = 8$）が一意に選択される。この解は自動的にFLW条件3（$8 \notin \{1,2,4\}$）を満たし、その非自明な因数分解は一意に $3 \times 3$ である。また素数 $\chi = 11, 13$ が棄却されるため、次の許容解は $\chi = 15 = 3 \times 5$（$k = 14$）へ不連続にジャンプする。

なお、偶数合成数 $\chi = 6 = 3 \times 2$（$k = 5$）の排除は内部カイラル電弱・ヒッグス代数からも独立に要求される：もし $\dim\mathcal{V}_{EW} = 2$ ならば右巻き一重項スロット $\mathbb{C}^1_R$ が存在できず、$\mathfrak{su}(6)$ 内に $\mathfrak{su}(3)_C \oplus \mathfrak{su}(2)_L$ と可換な $U(1)_Y$ も非対角ヒッグス二重項 $\Phi_H \in \mathrm{Hom}(\mathbb{C}^1_R, \mathbb{C}^2_L)$ も代数的に構成不可能だからである（$\dim\mathcal{V}_C \ge 3, \dim\mathcal{V}_{EW} \ge 3 \implies \chi \ge 9$）。

また単一裸リンク上のエニオン基底は $5+4$ の $\mathbb{Z}_2$ 融合パリティ超選択則に従う。圏論的には、唯一の非自明な単純カレントボソン $A = 0 \oplus 4$（$d_4 = 1, h_4 = 2, \theta_4 = +1$）の Bais–Slingerland エニオン凝縮により、半整数スピン4状態はモノドロミー $(-1)^{2j} = -1$ でバルクから開弦境界端点へ閉じ込められ、非閉じ込めバルク圏 $PSU(2)_8 \cong SO(3)_4$ は不動点分裂 $j = 2 \to 2_+ \oplus 2_-$ により対称な2セクター積 $\overline{\mathrm{Fib}} \boxtimes \overline{\mathrm{Fib}}$ へと分解する。ただし $\mathrm{rank}(\overline{\mathrm{Fib}}) = 2 < 3$ であるため単層の $0\oplus 4$ 凝縮単独では連続群 $G_{\mathrm{SM}}$ に届かず、粗視化されたマルチプラケット複合欠陥セル（Tube / リボン演算子代数）にわたるストリングネット凝縮写像 $\mathcal{U}_{\mathrm{cond}}: \mathcal{H}_9 \to \mathcal{H}_9^{\mathrm{eff}} \cong \mathcal{V}_C \otimes \mathcal{V}_{EW}$（$\dim\mathcal{V}_C = \dim\mathcal{V}_{EW} = 3$）を通じて内部自由度が再編成される（微視的導出は Problem 1）。離散回転整合性 $A_4 \subset SO(3) \subset SU(3)$ により空間ネットワーク次元は $D_{\mathrm{space}} = 3$ に固定され、3軸方向の欠陥折り畳みモード $\{\lvert X\rangle, \lvert Y\rangle, \lvert Z\rangle\}$（$A_4$ の既約3重項 $\mathbf{3}$）が3世代空間 $\mathbb{C}^3_{\mathrm{gen}}$（$N_{\mathrm{gen}} = D_{\mathrm{space}} = 3$）を張る。

**命題 1.3（$SU(2)_8$ の3基本不変量、ユニタリ Galois 分枝、およびモジュラー $S$ 行列射影; Lean 4: `zcyclo10_comm_ring_laws`, `su2_8_exact_quantum_dimensions`）**:  
$k = 8$（$\chi = 9$）と二分分岐多重度 $\gamma = 2$ から、3つの無次元不変量が一意に定まる：
$$\mathcal{D}^2(8) = \sum_{2j=0}^8 d_j^2 = 10(3+\sqrt{5}) \approx 52.3606798, \qquad \delta_\ell = \frac{\gamma}{\chi} = \frac{2}{9}\text{ rad}, \qquad \phi = \arg(q^2) = \frac{2\pi}{5}\text{ rad}.$$
商環 $\mathbb{Z}[c]/(c^4 - 5c^2 + 5)$（`ZCyclo10`、全可換環公理を形式証明済み）における Verlinde 漸化式とチェビシェフ列 $U_n(c/2)$ により、浮動小数点演算を一切用いずに以下が純代数的に証明される：(i) $d_2 = 1 + (2c^2 - 5)$ およびレベル8切断 $d_{9/2} = 0$（したがって $d_{1/2} = c > 0$ かつ $d_2 > 0$ を課すだけで4実根 $\pm 2\cos(\pi/10), \pm 2\cos(3\pi/10)$ から正ユニタリ分枝 $2c^2-5 = +\sqrt{5} > 0$ が一意選択される）；(ii) $\mathcal{D}_{\mathrm{low}}^2 = 4(3+\sqrt{5})$, $\mathcal{D}_{\mathrm{high}}^2 = 6(3+\sqrt{5})$（$\mathcal{D}_{\mathrm{low}}^2 : \mathcal{D}_{\mathrm{high}}^2 = 2 : 3$）；(iii) 非規格化モジュラー $S$ 行列 $\tilde{S}_{2s,2j} \equiv U_{(2s+1)(2j+1)}$ の全81成分にわたる対称性 $\tilde{S}^T = \tilde{S}$、対合 $\tilde{S}^2 = \mathcal{D}^2(8)\hat{I}_9$、および Levin–Wen ゼロフラックス射影恒等式 $\sum_{2s=0}^8 d_s \tilde{S}_{2s,2j} = \mathcal{D}^2(8)\delta_{j,0}$。一方、次の許容解 $k=14$（$\chi=15$）では $\mathcal{D}^2(14) \approx 210.19$（$\alpha_{EM}^{-1}(0) \approx 467$）となり現実世界から完全に乖離する。

### 1.3 $(4+1)$D 葉層化トポロジカルスラブ、量子 $6j$ 検証、およびホログラフィック UV スケール $\mu_*$

ハミルトニアン／状態準備の観点では、本ネットワークは3次元空間ストリングネット凝縮層 $\mathbf{x} \in \mathbb{R}^3$ が離散ホログラフィック繰り込み深さ $\tau$（連続スケール $s = \tau\ln 2$）に沿って積層した4次元空間テンソルネットワーク量子状態であり、親ハミルトニアンが生成する物理時間発展 $x^0$ と合わせて、カルツァ・クライン（KK）コンパクト化タワーを持たない **$(4+1)$D トポロジカルスラブ**を定義する。ギャップレスなゲージ場とカイラル物質モードは創発 $(3+1)$D ローレンツ物理 IR 境界 $(x^0, \mathbf{x})$（$\tau = \tau_{IR}$）上に局在し、内部スラブ座標 $\tau$ はドメインウォール・カイラル分離、層間非対角ヒッグス遷移リンク $U_\tau$、および Callan–Harvey アノマリー流入を担う。

`su2_8_mera_sm.py` において、アフィン許容条件 $j_a+j_b+j_c \le 8$ のもとで構成された全 $2,241$ 個の非空量子 $6j$ ブロック（$F$ 行列）の直交性（最大誤差 $1.6 \times 10^{-15}$）、局所ディスエンタングラー $u = F^\dagger R F$ のユニタリ性（$2.7 \times 10^{-15}$）、**全 $255,629$ 個の五角形恒等式（最大誤差 $1.8 \times 10^{-15}$）**、および**全 $6,105 \times 2$ 個の六角形恒等式 1 & 2（最大誤差 $2.5 \times 10^{-15}$）** が倍精度機械イプシロンで網羅検証されている。またホログラフィック面積・エントロピー関係 $a_{\mathrm{bond}}^2 = 4G\hbar\ln 9$ より、$\chi = 9$ の不変性がニュートン定数の時間不変性（$\dot{G}/G \equiv 0$）を保証する一方、連続計量のスピン2揺らぎ $g_{\mu\nu}(x)$ は Pachner 再三角形分割不変な状態和内部の長波長エンタングルメント・因果円錐配線揺らぎから生じ、最小ボンド長と二分MERAナイキストUV繰り込みスケール $\mu_* = \gamma/a_{\mathrm{bond}} = 2/a_{\mathrm{bond}}$ が以下に固定される：
$$a_{\mathrm{bond}} = 2\sqrt{\ln 9}\,\ell_P \approx 2.9646\,\ell_P, \qquad \Lambda_{BZ} = \frac{\pi}{a_{\mathrm{bond}}} = 1.0597\,M_P, \qquad \mu_* = \frac{2}{a_{\mathrm{bond}}} = \frac{M_P}{\sqrt{\ln 9}} = 0.6746\,M_P.$$

---

## 2. $\mathrm{End}(\mathcal{H}_9^{\mathrm{eff}})$ からの標準模型商群 $G_{\mathrm{SM}}$、16フェルミオン、単一ヒッグス二重項、強CP構造の創発

### 2.1 励起の4分類・ミラー自由度・フレーミング付き閉ループ暗黒物質

凝縮ネットワーク上の基本励起は境界条件により4種類に分類される：(1) 両端がIR境界にあるU字型開弦（光子等のゲージ励起）、(2) 片端がIR境界、反対側のミラー端が $Q_0$ で閉じるホログラフィックUV補助境界セクターにアンカーされたバルク貫通開弦（各運動量シェルのミラーパートナーが対応するUVカットオフ層で順次凍結される3世代 Weyl フェルミオン；3Dストリングネット端点の $2\pi$ リボンツイスト $-1$ から内部弱アイソスピンとは独立に時空スピノルとフェルミ統計が創発）、(3) 三価 Y 字ジャンクション（非可換グルーオン・弱ボソン）、(4) 開端点を持たない微視的閉ループ欠陥（冷たい暗黒物質 CDM）。閉ループ欠陥は厳密な $G_{\mathrm{SM}}$ 一重項 $(\mathbf{1}_C, \mathbf{1}_L)_0$ であり、非自明なリボン自己フレーミング（self-linking / writhe twist）または Hopf リンク不変量によって線張力による一点収縮から安定化され、かつ未ゲージ化の大域電荷ではなく凝縮相の**ゲージ化された離散フラックス／中心ホロノミー**によって真空対消滅から保護されるため、プランク質量領域 $M_{\mathrm{loop}} \sim \mathcal{O}(\mu_*\text{--}M_P)$ の超重粒子として振る舞う。

### 2.2 $\det\rho_9 = 1$ からの商群 $G_{\mathrm{SM}} = [SU(3)_C \times SU(2)_L \times U(1)_Y]/\mathbb{Z}_6$ の導出

粗視化有効ファイバー $\mathcal{H}_9^{\mathrm{eff}} = \mathcal{V}_C \otimes \mathcal{V}_{EW} \cong \mathbb{C}^3_C \otimes (\mathbb{C}^2_L \oplus \mathbb{C}^1_R)$ 上の作用 $\rho_9(g_3, g_2, z) = g_3 \otimes \mathrm{diag}(z^{q_L}g_2, z^{q_R})$ に対し、特殊ユニタリ条件 $\det\rho_9 \equiv 1$（$\mathrm{Tr}_{\mathcal{H}_9^{\mathrm{eff}}}[Y] = 0$）と最小二重項電荷 $q_L = +1$ を課すと $3(2q_L + q_R) = 0$ より一意に $q_R = -2$ が強制され、$\mathcal{H}_9^{\mathrm{eff}} \cong Q_L(\mathbf{3}_C, \mathbf{2}_L)_{+1/6} \oplus d_R(\mathbf{3}_C, \mathbf{1}_L)_{-1/3}$ が選ばれる（$Q_L \oplus u_R$ は除外）。さらに核 $\ker\rho_9 = \{\rho_9 = \hat{I}_9\}$ では $(3,3)$ ブロックから直ちに $g_3 = z^2\hat{I}_3 \implies 1 = \det g_3 = z^6$ および $g_2 = z^{-3}\hat{I}_2 = \pm\hat{I}_2$ が任意の $z \in U(1)$（無理数位相を含む全実数位相）に対して従い、$(e^{2\pi i/3}\hat{I}_3, -\hat{I}_2, e^{2\pi i/6})$ が生成する巡回群 $\ker\rho_9 \cong \mathbb{Z}_6$ によって標準模型の大域商群 $G_{\mathrm{SM}}$ が一意に導かれる（**定理 2.1**: `su9_traceless_forces_dR`, `rational_phase_forces_z6_quantization`, `z6_cyclic_group_isomorphism`）。

### 2.3 バルク接続 vs 因子化共変ホッピング $\overline{U}_\mu^{(16)}$：全16フェルミオンと全アノマリー相殺

バルク接続（ゲージ場・ヒッグス場）は活性ボンド上の $i\mathfrak{su}(9) \subset \mathrm{End}(\mathcal{H}_9^{\mathrm{eff}})$ に制限される一方、開弦端点は各テンソル因子で活性チャネルまたは自明フラックス真空枝（$\lvert 0_C\rangle, \lvert 0_{EW}\rangle$）に終端し、16次元の1世代端点空間
$$\overline{\mathcal{H}}_{\mathrm{gen}} = \big(\mathbb{C}\lvert 0_C\rangle \oplus \mathcal{V}_C\big) \otimes \big(\mathbb{C}\lvert 0_{EW}\rangle \oplus \mathcal{V}_{EW}\big)$$
を構成する。バルク9次元空間リンクユニタリ $U_\mu^{(9)} = U_\mu^{(C)} \otimes U_\mu^{(EW)} = (e^{i\frac{2}{3}\theta_\mu}\tilde{U}_\mu^{(3)}) \otimes \mathrm{diag}(e^{-i\frac{1}{2}\theta_\mu}\tilde{U}_\mu^{(2)},\, e^{-i\theta_\mu})$（$\det U_\mu^{(9)} \equiv 1$）は、因子化平行移動演算子 $\overline{U}_\mu^{(16)} = (1 \oplus U_\mu^{(C)}) \otimes (1 \oplus U_\mu^{(EW)})$ によって真空枝上のレプトンや $u_R$ にも追加ゲージボソンを一切伴わず厳密な局所 $G_{\mathrm{SM}}$ 共変微分を与える。

**定理 2.2（16個の Weyl フェルミオン・電磁電荷整合性・全6アノマリー相殺; Lean 4: `generation_16_complete_and_charges`, `all_six_anomalies_cancel`, `su3_cartan_cubic_anomaly_cancel`）**:  
$\overline{\mathcal{H}}_{\mathrm{gen}}$ の展開は重複やエキゾチック粒子なしに標準模型1世代の全6多重項・計16状態（$\nu_R, L_L, e_R, u_R, Q_L, d_R$）と正しい電磁電荷 $Q_{EM} = T_3^L + Y$ を再現し、$\ker\overline{\rho}_{16} = \ker\rho_9 \cong \mathbb{Z}_6$ を保つ。カイラル次数演算子 $\Gamma_\chi = \hat{I}_{4,C} \otimes \mathrm{diag}(-1,+1,+1,-1)$ のもとで、$\mathbf{3}_C$（3乗和 $-6$）と $\bar{\mathbf{3}}_C$（$+6$）を真に識別する第2カルタン生成子 $2\sqrt{3}T_8^C = \mathrm{diag}(+1,+1,-2)$ の3次トレースを含む全5種類の摂動カイラルアノマリー超トレースおよび運動項混合が恒等的にゼロとなり、かつ左巻き $SU(2)_L$ 二重項数は4対（偶数・右巻き0個）となって Witten の大域 $SU(2)_L$ アノマリーも相殺される。さらに $Q_0$ でのマヨラナ反射が未ゲージ化 $U(1)_{B-L}$ を破り $G_{\mathrm{SM}}$ が真の $/\mathbb{Z}_6$ 商を持つため、5次元スピン・コボルディズム群 $\Omega_5^{\mathrm{Spin}}(BG_{\mathrm{SM}}) = 0$（García-Etxebarria & Montero 2019; Davighi, Gripaios & Lohitsiri 2020）が成立し、非摂動 Dai–Freed 大域アノマリー障害も完全に消滅する。

### 2.4 $3 \times 3$ 行列対合・層間スラブリンク $U_\tau$ としての単一ヒッグス二重項・レプトクォーク排除・強CP

**定理 2.3 & 命題 2.4（Lean 4: `su3_ew_matrix_decomposition`, `no_extra_zprime_boson`, `higgs_adjoint_commutator_closure`, `su9_80d_and_no_leptoquarks`）**:
1. $\gamma_{EW} = \mathrm{diag}(+1,+1,-1)$ による共役対合のもとで、$\hat{I}_3 \otimes i\mathfrak{su}(3)_{EW}$（実8次元）は4次元カイラル偶ゲージ部分代数 $i(\mathfrak{su}(2)_L \oplus \mathfrak{u}(1)_Y)$（トレースレス条件により余剰 $Z'$ ボソンは恒等的に排除）と、4次元カイラル奇の単一複素ヒッグス二重項 $\Phi_H \in \mathrm{Hom}(\mathbb{C}^1_R, \mathbb{C}^2_L)$（行列交換子固有値 $6Y = +3, 2T_3^L = \pm 1$）へと $\mathbb{Z}_2$ 次数付きリー代数として一意に直和分解する。
2. 随伴奇接続 $X_{\mathrm{odd}}$ 上では全体中心位相が可換消去された特殊ユニタリ射影 $\tilde{U}_\mu^{(EW)} \in SU(3)_{EW}$（$\det\tilde{U}_\mu^{(EW)} \equiv 1$）が作用するため、$\tilde{\Phi}_H^a \equiv \epsilon^{ab3}(X_{\mathrm{odd}})^3{}_b = (i\sigma_2\Phi_H^*)^a \sim (\mathbf{1}_C, \mathbf{2}_L)_{-1/2}$ が $\mathbb{C}^1_R$ インデックス $3$ を内部飽和し、ゲージ不変な三価頂点 $u_R(\lvert 0_{EW}\rangle) \to Q_L(\mathbb{C}^2_L)$ を媒介する。
3. **なぜ $i[O_1, O_2] \neq 0$ でもツリーレベル $\lambda_{H,\mathrm{lat}}(\mu_{UV}) = 0$ か**: カイラル偶ゲージ接続 $A_\mu$ が $(3+1)$D 層内リンクに住むのに対し、カイラル奇ヒッグス接続 $\Phi_H$ は1次元の内部スラブ座標 $\tau$ に沿う**層間遷移リンク $U_\tau = \exp(i a_{\mathrm{bond}} X_{\mathrm{odd}})$** 上に住む。内部スラブ方向が1次元であるため反対称内部曲率は $F_{\tau\tau} \propto [X_{\mathrm{odd}}, X_{\mathrm{odd}}] \equiv 0$ と恒等的に消滅し（混合運動項プラケット $F_{\mu\tau}^2 \sim \lvert D_\mu\Phi_H\rvert^2$ のみが残る）、三価MERA頂点と合わせて裸の格子四次結合 $\lambda_{H,\mathrm{lat}}(\mu_{UV}) = 0$ が幾何学的に強制される。
4. $\mathrm{End}(\mathcal{H}_9^{\mathrm{eff}})$ の全81基底作用素（80次元 $i\mathfrak{su}(9)$）において、64個の混合モード $(\mathbf{8}_C, \mathbf{8}_{EW})$ は $24$ 個の $(\mathbf{8}_C, \mathbf{3}_L)_0^{\mathrm{even}}$、$8$ 個の $(\mathbf{8}_C, \mathbf{1}_L)_0^{\mathrm{even}}$、および $32$ 個の色八重項二重項 $\Phi_8 \oplus \Phi_8^\dagger \sim (\mathbf{8}_C, \mathbf{2}_L)_{\pm 1/2}^{\mathrm{odd}}$（$24+8+32=64$）へ分解し $\mu_*$ でギャップ化する。また全81作用素でバリオン数変化は厳密に $\Delta B = 0$ かつ $6\Delta Y \in \{-3, 0, +3\}$ のみを取り、$SU(5)$ 陽子崩壊レプトクォーク $(X, Y)$（$6\Delta Y = \pm 5$）は代数的に存在しない。
5. **符号問題回避とツリー強CP**: 決定論的線形テンソル縮約により確率的モンテカルロ法のフェルミオン符号問題を原理的に回避する。またベクトル的 $SU(3)_C$ パリティ（$\theta_{QCD} = 0$）、実 $F$ シンボル頂点と世代3軸間の組紐ホロノミー $\exp(i X_{\mathrm{braid}}) \in SU(3)_{\mathrm{gen}}$（$\det = +1$）、および正定値エルミート巡回質量行列（$\det M_{u,d} > 0$）により、アクシオンなしでツリーレベル $\bar{\theta}_{QCD}|_{\mathrm{tree}} = 0$ が成立する。

---

## 3. 量子次元ゲージ統一、$\mathbb{Z}_9$ 磁気バイオン階層性、および2ループ極質量マッチング

### 3.1 UV プラケット剛性公準とパリティ強制ねじれシフト $(0, -3, +3)$

**公準 3.1（UV 最小プラケット剛性）**: プランクUV境界領域 $\mu_{UV} \in [\mu_*, M_P]$ において、カイラルねじれシフト前の裸の逆ゲージ結合定数は Levin–Wen 最小プラケット射影演算子 $\hat{P}_p^{(0)} = \frac{1}{\mathcal{D}^2(8)}\widetilde{W}_p$ の一様ギャップ（総量子次元二乗）に等しい：
$$\alpha_{\mathrm{bare}}^{-1}(\mu_{UV}) = \mathcal{D}^2(8) = 10(3+\sqrt{5}) \approx 52.3606798.$$
命題1.3で形式証明されたモジュラー $S$ 直交性 $\sum_{2s=0}^8 d_s \tilde{S}_{2s,2j} = \mathcal{D}^2(8)\delta_{j,0}$ により、線形ファイバートレース $\mathrm{Tr}_{\mathbf{9}}$（$1:1:1/3$）とは異なり全非自明フラックスが一様な射影ペナルティ $\mathcal{D}^2(8)$ を受け、未破れの電磁電荷量子化 $Q_{EM} = T_3^L + Y$ が $Y$ のスケールを $T_3^L$ に1対1ロックする。

**定理 3.2（ベクトルパリティ超トレースと整数ねじれシフト $(0, -3, +3)$; Lean 4: `derived_parity_and_torsion_shifts`, `parity_enforced_torsion_shifts`）**:  
全16状態にわたる2次カイラル超トレース $I_a^{(1)} \equiv \mathrm{Tr}_{16}[\Gamma_\chi(6Q_a)^2]$ は仮定なしで $I_{SU(3)}^{(1)} = 0$, $I_{EM}^{(1)} = 0$, $I_{SU(2)}^{(1)} = +72$, $I_{U(1)_Y}^{(1)} = -72$ を与える。3D空間スラブ境界フェルミオン積分における Redlich のパリティ異常（$1/(4\pi)$ 位相規格化と1ループ因子が相殺し、$1/(2\pi)$ ループ抑制なしの半整数応答 $-\frac{1}{2}\mathrm{Tr}[\Gamma_\chi Q_a^2]$ を生成）を複素化ホロノミー結合 $\tau_a = \frac{\theta_a}{2\pi} + i\alpha_a^{-1}$ の実部剛性へ射影する3世代（$N_{\mathrm{gen}}=3$）境界応答アンザッツ $\Delta_a = -\frac{3}{72}I_a^{(1)}$ と組み合わせると、剰余ゼロの整数除算により
$$(\Delta_3,\, \Delta_2,\, \Delta_Y) = (0,\, -3,\, +3) \in \mathbb{Z}^3 \quad \Longrightarrow \quad \big(\alpha_3^{-1},\, \alpha_2^{-1},\, \alpha_Y^{-1}\big)\big|_{\mu_{UV}} = \big(52.3607,\, 49.3607,\, 55.3607\big)$$
（$\sin^2\theta_W(\mu_{UV}) \approx 0.4714$）が一意に定まる。$M_P \to M_Z \to 0$ の解析的1ループ基準ラン（適合定数なし、$\Delta_{\mathrm{pert}} = +5.2934$）の時点で $\alpha_{EM}^{-1}(0)|_{\mathrm{1L}} = 136.82$, $\alpha_s(M_Z)|_{\mathrm{1L}} = 0.1187$, $\sin^2\theta_W(M_Z)|_{\mathrm{1L}} = 0.2308$ と実験値を $0.16\%\text{--}0.6\%$ 精度で再現する。

### 3.2 コンパクト格子 $\mathbb{Z}_9$ スラブ磁気バイオン対と電弱階層性

UVルート $\tau = 0$（親 $SU(9)$ ファイバーの全9成分が活性）からIR境界まで内部スラブを非局所に貫く分数インスタントン構成子は、UV端の親 $\mathbb{Z}_9$ 中心ねじれにより $1/\chi = 1/9$ 単位に量子化されつつ、最大ハイパーチャージねじれを持つ $SU(2)_L$ 一重項 $\mathbb{C}^1_R$（$6Y_{EW}=-6$）を架橋する層間ヒッグス接続 $\Phi_H$ に対してフレーミングシフト済み $U(1)_Y$ 剛性 $\mathcal{D}^2(8)+3$ を積分する：
$$S_{\mathrm{frac}}^{(Y)} = \frac{2\pi}{9}\big[\mathcal{D}^2(8) + 3\big] \approx 38.6490 \quad \Longrightarrow \quad \Lambda_{EW}(\mu_{UV}) = \mu_{UV} e^{-S_{\mathrm{frac}}^{(Y)}} = \begin{cases} \mathbf{200.3\text{ GeV}} & (\mu_{UV} = M_P), \\ \mathbf{135.1\text{ GeV}} & (\mu_{UV} = \mu_*). \end{cases}$$
$Q_{\mathrm{top}} = 0$ の相関磁気バイオン対 $[\mathcal{M}\overline{\mathcal{M}}]$（総作用 $2S_{\mathrm{frac}}^{(Y)}$）はフェルミオンゼロモードを対で持ち上げ、タキオン質量二乗 $-\mu_H^2 \sim \Lambda_{EW}^2 > 0$ を誘起して17桁の階層性 $e^{-38.6490} = 1.640 \times 10^{-17}$ を中間スケールなしで直接生成する（局所MERA臨界条件は局所摂動カウンターターム $\delta\mu_{H,\mathrm{pert}}^2 \propto \mu_*^2$ のみを相殺し、大域スラブ巻き付きバイオン振幅は消去しない）。

### 3.3 自己無撞着8変数2ループ RGE・2ループ極質量マッチング・UV格子閾値診断

層間リンク曲率消失 $F_{\tau\tau} \equiv 0$ と三価MERA頂点に基づく UV 平坦臨界条件 $\lambda_{H,\mathrm{lat}}(\mu_{UV}) = \beta_{\lambda_H,\mathrm{lat}}(\mu_{UV}) = 0$ では、非ねじれ真空枝 $\lvert 0_{EW}\rangle$ に終端して低エネルギーへ伝播する唯一のクォーク $u_R$（**命題 3.3**）が4次結合を **$99.999993\%$ トップ飽和**（$y_t(\mu_{UV}) = 0.3874$、非トップ $y^4$ 寄与比 $6.77 \times 10^{-8}$）させ、ゼロ閾値 `[0-th]` 軌道全体で $\min_\mu \lambda_H(\mu) = 0.0 \ge 0$ を保証する。

`su2_8_mera_sm.py` の4段階自己無撞着2ループソルバー（バイオン初期シード $200.27\text{ GeV}$ vs $135.11\text{ GeV}$ に対する不動点差 $< 10^{-12}\text{ GeV}$；2ループQCD $c_2^{(6)}(0) = 10.903228368$ ＋ 1ループ全EW+QEDトップ極変換；1ループ全EW ＋ 2ループQCD ＋ 4次元Duffy–Gauss–Legendre求積による等質量スカラーカイト積分 $\hat{M}_{hhhhh}(1) = 0.923631827$ を含む完全 $N_c^{2,1,0}$ 2ループゲージレスヒッグス極ソルバー）をホログラフィックUVスケール $\mu_* = 0.6746\,M_P$（`[0-th]`）で実行すると、全観測量が同時に実験値近傍へ収束する：
- $\mathbf{\alpha_{EM}^{-1}(0) = 137.12}$（実験値 $137.035999$ に対し $+0.06\%$）
- $\mathbf{\alpha_s^{(5)}(M_Z) = 0.1205}$（実験値 $0.1180 \pm 0.0009$）
- $\mathbf{\sin^2\hat{\theta}_W(M_Z) = 0.2338}$（実験値 $0.23122 \pm 0.00004$）
- $\mathbf{M_t^{\mathrm{pole}} = 173.89\text{ GeV}}$（実験値 $172.57 \pm 0.29\text{ GeV}$ に対し $+0.77\%$）
- $\mathbf{M_H^{\mathrm{pole}} = 131.47\text{ GeV}}$（実験値 $125.20 \pm 0.11\text{ GeV}$ に対し $+5.0\%$）

さらに2ループ逆算診断により、$\alpha_s^{(5)}(M_Z) = 0.1180$ への一致に必要な $\mu_*$ での真のUV QCD格子閾値は $\mathcal{D}^2(8)$ のわずか **$0.33\%$**（$\Delta_3^{\mathrm{lat}}(\mu_*) = +0.1728$）であり、PDG結合定数に整合させた3ゲージ閾値 $\Delta_{(3,2,Y)}^{\mathrm{lat}}(\mu_*) = (+0.1726, -0.3440, +0.2600)$（命題2.4の $24\oplus 8\oplus 32$ モードの実基底2次指数比と符号整合）のもとでの純SM平坦臨界値は $(M_t^{\mathrm{pole}}, M_H^{\mathrm{pole}}) = (172.74, 130.82)\text{ GeV}$ となる。ここからカットオフ運動量 $p \sim 1/a_{\mathrm{bond}}$ における非線形コンパクトプラケット項と64ギャップモードの1ループブリルアンゾーン閾値 $\Delta\lambda_H^{\mathrm{lat}}(\mu_*) = -0.01762$（単独、$\Delta y_t^{\mathrm{lat}} = 0$）を入れると $(172.71, 125.20)\text{ GeV}$、サブパーセントのトップ閾値 $\Delta y_t^{\mathrm{lat}}(\mu_*) = -0.00070$（$-0.18\%$；未包含の3–4ループIR QCD極変換補正 $\sim +0.7\text{ GeV}$ を加味しても $\sim -0.6\%$ 規模）と $\Delta\lambda_H^{\mathrm{lat}}(\mu_*) = -0.01672$ を組むと $(172.57, 125.20)\text{ GeV}$ が厳密に再現される（$\min_\mu\lambda_H \approx -0.017$ は物理カットオフ $a_{\mathrm{bond}}$ の高次元プラケット演算子で大域安定化される）。

---

## 4. 3世代フレーバー幾何学、$+2\pi/3$ 整列有理 Koide 公式、混合行列、および全19観測量

### 4.1 $+2\pi/3$ $\mathbb{Z}_3$ 中心フラックス整列巡回質量演算子と有理 Koide 部分空間公式（$N = 3$ 一意性）

空間3軸基底 $\{\lvert X\rangle, \lvert Y\rangle, \lvert Z\rangle\}$ 上の巡回シフト行列 $C$ に1単位の $\mathbb{Z}_3$ 中心フラックス位相オフセット $+2\pi/3$ を伴う最近接軸ホッピングを考えると、エルミート質量平方根演算子
$$M_f^{1/2} = \mu_0^{(f)}\left[\hat{I}_3 + \frac{\kappa_f}{2}e^{i(\delta_f + 2\pi/3)}C + \frac{\kappa_f}{2}e^{-i(\delta_f + 2\pi/3)}C^\dagger\right]$$
は、事後的な行・列置換行列を一切挟まず離散フーリエ行列 $(F_3)_{jk} = \frac{1}{\sqrt{3}}e^{2\pi i jk/3}$ によって直接対角化され（`su2_8_mera_sm.py` 検証誤差 $4.5 \times 10^{-16}$）、固有値
$$\sqrt{m_k^{(f)}} = \mu_0^{(f)} r_k^{(f)} = \mu_0^{(f)}\left[1 + \kappa_f \cos\left(\frac{2\pi(k+1)}{3} + \delta_f\right)\right] \qquad (k \in \{0, 1, 2\})$$
は $0 < \delta_f < \pi/3$ を満たす全4セクター（$\ell, d, u, \nu$）で自動的に昇順の第1・第2・第3世代 $\lvert r_0^{(f)}\rvert < r_1^{(f)} < r_2^{(f)}$ に整列する。

- **荷電レプトン（Tier 1、IR オンシェル極質量）**: $\kappa_\ell^2 = 2$（$\vartheta_\ell = 45^\circ \implies Q_\ell = 2/3$）かつ $\delta_\ell = \gamma/\chi = 2/9\text{ rad}$ より、$m_\mu/m_e = 206.770$（実験極比 $206.76828$ と $0.0008\%$ 一致）、$m_\tau/m_e = 3477.47$（実験値 $3477.23 \pm 0.23$）。無閉じ込め無色開弦端点の固有値は cMERA フローの物理 IR 境界におけるオンシェル極観測量に対応する（1ループ QED 対数シフト $-1.86\%$ の Faddeev–Kulish ドレッシング相殺導出は Problem 3）。
- **クォーク（Tier 2、摂動電弱対称性破れ基準スケール $\mu = M_Z$ での $\overline{\mathrm{MS}}$ 比）**: 標準正準部分空間次元 $D_\ell = \dim\mathbb{C}^3_{\mathrm{gen}} = 3$, $D_d = \dim\mathcal{H}_{\mathrm{low}} = 4$, $D_u = \dim\mathcal{H}_9 = 9$ によるランク欠損公式
  $$Q_f = 1 - \frac{1}{D_f} \quad \Longrightarrow \quad \big(Q_\ell,\, Q_d,\, Q_u\big) = \left(\frac{2}{3},\; \frac{3}{4},\; \frac{8}{9}\right)$$
  が成立し、一般の $SU(N)$（$N \ge 2, \chi = N^2$）においてカシミールシフト $\kappa_u^2 = 2 + C_2(\mathbf{N})$ と全ボンド欠損 $1 - 1/N^2$ が一致する解は整数3次方程式 $(N-3)(N^2-N-4)=0$ より **$N = 3$（$\chi = 9$）のみ**であることが全自然数 $N \ge 2$ で形式証明される（**定理 4.1**: `koide_n3_unique`）。遮蔽位相 $\delta_d = \frac{4}{9}\delta_\ell = \frac{8}{81}$, $\delta_u = \delta_\ell\sin^2\theta_W(M_Z)$ より $m_s/m_d = 19.81$, $m_b/m_s = 54.59$, $m_t/m_c = 277.8$、およびゼロ近傍最小根 $r_0^{(u)} \approx 0.00726$ を持つ $m_c/m_u = 544.6$（1ループ $s_W^2$）／$565.9$（PDG $s_W^2$）が得られる。

### 4.2 双ユニタリ湯川構造、ユニタリ CKM / PMNS 行列、および倍ねじれマヨラナ・ニュートリノ

- **クォーク CKM 行列**: $s_{12}^q = \sin(2/9) = 0.2204$（Tier 1）、空間射影 $s_{23}^q = \frac{\sqrt{3}}{2}\sin^2(2/9) = 0.0421$, $s_{13}^q = \frac{1}{3}\sin^3(2/9) = 0.00357$（Tier 2）、および $j=1$ リボンツイスト $\delta_{CKM} = \phi = 2\pi/5 = 72^\circ$ より、厳密ユニタリ CKM 行列の Jarlskog 不変量は $J_{CKM} = \mathbf{3.07 \times 10^{-5}}$（実験値 $(3.08 \pm 0.15) \times 10^{-5}$）。
- **レプトン双ユニタリ湯川行列と PMNS 混合**: $+2\pi/3$ オフセットにより $F_3$ の列 $k=0,1,2$ が直接 $D_\ell = \mathrm{diag}(m_e, m_\mu, m_\tau)$ に整列し、非可換弱アイソスピンフレーミング（$I_{SU(2)}^{(1)} = +72$）を持つ左巻き二重項 $L_L$ のみが軽い $(1,2)$ 平面で1ステップ境界ホロノミー $U_{12}(2/9, 2\pi/5)$ を受ける。双ユニタリ湯川行列 $Y_\ell = (F_3 U_{12})D_\ell F_3^\dagger$ は Koide スペクトル $Y_\ell^\dagger Y_\ell = F_3 D_\ell^2 F_3^\dagger$ を機械精度（$5.5 \times 10^{-17}$）で不変に保ちつつ、$Q_0$ での Klein 四元群 $K_4 \triangleleft A_4$ 保存反射（$V_{L,\nu} = F_3 U_{TBM}$）と結合してフリーパラメータなしの Tri-bimaximal-Cabibbo 混合 $U_{PMNS}^{(1)} = U_{12}^\dagger(2/9, 2\pi/5) U_{TBM}$ を与え、
  $$\theta_{12}^\nu = 32.98^\circ\ (\sin^2\theta_{12}^\nu = 0.2962), \quad \theta_{23}^\nu = 44.29^\circ, \quad \theta_{13}^\nu = 8.97^\circ, \quad \delta_{CP}^\nu = \mathbf{259.08^\circ}\ (J_{CP}^\nu = -0.0341)$$
  を導く。2次ねじれ切断誤差帯 $\Delta\theta^{(2)} = \frac{1}{\sqrt{3}}\sin^2(2/9) = \mathbf{\pm 1.61^\circ}$ の内部に、2026年 JUNO 初測定 $\theta_{12}^\nu = 33.78^\circ \pm 0.54^\circ$ および T2K+NOvA 合同解析値からの偏差 $(-0.80^\circ, -1.51^\circ, +0.43^\circ)$ がすべて収まる。
- **倍ねじれ符号付きマヨラナ・ニュートリノ**: 次元5 Weinberg 演算子では2本の左巻きレプトン枝の融合により先頭位相が $\delta_\nu^{(0)} = 2\delta_\ell = 4/9\text{ rad}$ となり、正値境界 $\pi/12$ を越えて $k=0$ 固有値のみが負（$r_0^{(\nu)} \approx -0.1650 < 0$、振動入力ゼロの先頭比 $\Delta m_{21}^2/\Delta m_{31}^2 = 0.02313$）に反転して符号付き Koide 関係 $Q_\nu^{(-,+,+)} = 2/3$ を導出する。外部2入力 $(\Delta m_{21}^2, \Delta m_{31}^2)$ と解くことで**順階層（Normal Ordering: $m_1 < m_2 < m_3$）**が一意選択され、$(m_1, m_2, m_3) = (0.36, 8.62, 50.07)\text{ meV}$、$\sum m_\nu = 0.0590\text{ eV}$、$m_{\beta\beta} = 1.10\text{ meV}$（一般位相包絡帯 $[1.03, 3.95]\text{ meV}$；有効位相シフト $\Delta\delta_\nu = +0.03365 < \sin^2(2/9) = 0.04858$）が確定する。

### 4.3 代表19観測量の総括比較表（Table 2 同期）

| # | 観測量 | Tier | $SU(2)_8$ MERA 理論式（$k=8,\chi=9,\gamma=2$） | 理論予言値（2L: $\mu_*, M_P$ `[0-th]`） | 実験値（PDG / NuFIT / JUNO） |
| :- | :--- | :-: | :--- | :--- | :--- |
| 1 | 荷電レプトン Koide $Q_\ell$ | **T1** | $1 - 1/\dim\mathbb{C}^3_{\mathrm{gen}}$ ($\vartheta_\ell = 45^\circ$) | **$2/3$** ($0.666667$) | $0.666661 \pm 0.000007$ |
| 2 | 下型クォーク Koide $Q_d(M_Z)$ | T2 | $1 - 1/\dim\mathcal{H}_{\mathrm{low}}$ ($\kappa_d^2 = 5/2$) | **$3/4$** ($0.7500$) | $0.7469 \pm 0.0030$ |
| 3 | 上型クォーク Koide $Q_u(M_Z)$ | T2 | $1 - 1/\dim\mathcal{H}_9$ ($\kappa_u^2 = 10/3$) | **$8/9$** ($0.8889$) | $0.8878 \pm 0.0020$ |
| 4 | 質量比 $m_\mu / m_e$ | **T1** | 巡回固有値（$\delta_\ell = 2/9$, IR極） | **$206.770$** | $206.76828$ |
| 5 | 質量比 $m_\tau / m_e$ | **T1** | 巡回固有値（$\delta_\ell = 2/9$, IR極） | **$3477.47$** | $3477.23 \pm 0.23$ |
| 6 | 質量比 $m_s / m_d(M_Z)$ | T2 | $\kappa_d^2 = 5/2,\ \delta_d = 8/81$ | **$19.81$** | $19.89 \pm 0.25$ |
| 7 | 質量比 $m_b / m_s(M_Z)$ | T2 | $\kappa_d^2 = 5/2,\ \delta_d = 8/81$ | **$54.59$** | $53.3 \pm 1.5$ |
| 8 | 質量比 $m_t / m_c(M_Z)$ | T2 | $\kappa_u^2 = 10/3,\ \delta_u = \frac{2}{9}\sin^2\theta_W^{\mathrm{1L}}$ | **$277.8$** | $277 \pm 8$ |
| 9 | 質量比 $m_c / m_u(M_Z)$ | T2 | $\kappa_u^2 = 10/3,\ \delta_u = \frac{2}{9}\sin^2\theta_W(M_Z)$ | **$544.6$** (1L) / $565.9$ (PDG $s_W^2$) | $500 \pm 35$ |
| 10 | 微細構造定数逆数 $\alpha_{EM}^{-1}(0)$ | **T1** | $[\hat{\alpha}_{EM}^{-1}(M_Z)+\Delta_{\mathrm{pert}}]/[1-\Delta\alpha_{\mathrm{had}}^{(5)}]$ | 1L: $136.82$ / **2L: ($137.12$, $137.37$)** | $137.035999$ |
| 11 | 強い結合定数 $\alpha_s(M_Z)$ | **T1** | $[\mathcal{D}^2(8) + \Delta_3]^{-1}$ `[0-th]` | **1L: $0.1187$** / 2L: ($0.1205$, $0.1276$) | $0.1180 \pm 0.0009$ |
| 12 | ワインバーグ角 $\sin^2\theta_W(M_Z)$ | **T1** | $\hat{\alpha}_2^{-1}/(\hat{\alpha}_2^{-1}+\hat{\alpha}_Y^{-1})$ `[0-th]` | **1L: $0.2308$** / 2L: ($0.2338$, $0.2318$) | $0.23122 \pm 0.00004$ |
| 13 | $\mathbb{Z}_9$ バイオン電弱スケール $\Lambda_{EW}$ | **T1** | $\mu_{UV}\exp(-\frac{2\pi}{9}[\mathcal{D}^2(8)+3])$ | **$200.3$** ($M_P$) / **$135.1$** ($\mu_*$) GeV | $\mathcal{O}(10^2)\text{ GeV}$ ($174\text{--}246$) |
| 14 | ヒッグス極質量 $M_H^{\mathrm{pole}}$ (2L) | **T1** | $\lambda_H = \beta_{\lambda_H} = 0$ `[0-th]` | **$\mu_*: 131.47\text{ GeV}$** ($M_P: 135.07$) | $125.20 \pm 0.11\text{ GeV}$ |
| 15 | トップ極質量 $M_t^{\mathrm{pole}}$ (2L) | **T1** | $\lambda_H = \beta_{\lambda_H} = 0$ `[0-th]` | **$\mu_*: 173.89\text{ GeV}$** ($M_P: 178.30$) | $172.57 \pm 0.29\text{ GeV}$ |
| 16 | PMNS混合角 $(\theta_{12}^\nu,\theta_{23}^\nu,\theta_{13}^\nu)$ | **T1** | $U_{12}^\dagger(\frac{2}{9},\frac{2\pi}{5})U_{TBM}$ ($\pm 1.61^\circ$) | **$32.98^\circ,\ 44.29^\circ,\ 8.97^\circ$** | $33.78^\circ,\ 45.8^\circ,\ 8.54^\circ$ |
| 17 | CKM混合 $s_{12}$ / $(s_{23}, s_{13})$ | **T1**/T2 | $\sin\delta_\ell$ / $(\frac{\sqrt{3}}{2}\sin^2\delta_\ell, \frac{1}{3}\sin^3\delta_\ell)$ | **$0.2204$** / $0.0421,\ 0.00357$ | $0.2250,\ 0.0418,\ 0.00369$ |
| 18 | クォーク CP 不変量 $J_{CKM}$ | **T1**+T2 | $c_{12}s_{12}c_{23}s_{23}c_{13}^2s_{13}\sin(2\pi/5)$ | **$3.07 \times 10^{-5}$** | $(3.08 \pm 0.15) \times 10^{-5}$ |
| 19 | 強CP角 $\bar{\theta}_{QCD}$ | **T1** | ベクトル $SU(3)_C$ & エルミート巡回 | **$0$**（ツリー；UV 1L $\to$ Sec. 6） | $< 10^{-10}$ |

---

## 5. 定量的盲検予言とポパー的反証条件（Table 3 同期）

| 盲検予言・反証テスト項目 | $SU(2)_8$ MERA-SM (`v1.0.0`) の予言と反証条件 | 検証ターゲット実験 |
| :--- | :--- | :--- |
| レプトン Dirac CP 位相 $\delta_{CP}^\nu$ | **$259.08^\circ \pm 5.0^\circ$** ($-100.92^\circ$, $J_{CP}^\nu = -0.0341 \pm 0.0020$) | Hyper-Kamiokande / DUNE |
| 大気ニュートリノ混合角 $\theta_{23}^\nu$ | **$44.29^\circ \pm 1.61^\circ$**（準最大混合） | Hyper-K / DUNE / IceCube |
| ニュートリノ質量階層 | **順階層（Normal Ordering: $m_1 < m_2 < m_3$）**（逆階層確定で即反証） | JUNO / Hyper-K / DUNE |
| 個別質量と宇宙論的質量和 $\sum m_\nu$ | **$(0.36,\ 8.62,\ 50.07)\text{ meV}$**、**$\sum m_\nu = 0.0590 \pm 0.0004\text{ eV}$** | Euclid / DESI / CMB-S4 |
| $0\nu\beta\beta$ 有効マヨラナ質量 $m_{\beta\beta}$ | **$1.10\text{ meV}$** [$1.03\text{--}3.95$]；**LEGEND-1000 / nEXO での厳密なヌル信号（$> 9\text{ meV}$ 検出で即反証）** | LEGEND-1000 / nEXO |
| $SU(5)$ 陽子崩壊 $p \to e^+\pi^0$ | $10^{34}\text{--}10^{35}\text{ yr}$ 領域で**厳密に不在**（検出で即反証） | Hyper-Kamiokande / DUNE |
| 5つの不在反証（SUSY / Axion / WIMP / 第4世代・$Z'$・2HDM） | **すべて不在**（いずれか1つでも $5\sigma$ 発見されれば本理論は反証される） | HL-LHC / ADMX / XLZD |

---

## 6. 第一原理テンソル縮約への3つの未解決数学問題（Section 6 同期）

1. **Problem 1（マルチプラケット凝縮 $\mathcal{U}_{\mathrm{cond}}$、モジュラー $S$ 剛性・Redlich フレーミング境界整合、および1ループUV格子閾値）**:  
   Bais–Slingerland $A = 0 \oplus 4$ ボソン凝縮（半整数スピンの境界閉じ込めと $\overline{\mathrm{Fib}} \boxtimes \overline{\mathrm{Fib}}$ 分解）をマルチプラケット Tube 代数へ拡張して $\mathcal{U}_{\mathrm{cond}}$ と局所 $G_{\mathrm{SM}}$ ガウス則を導出し、連続曲率展開での $1:1:1$ 射影剛性 $\mathcal{D}^2(8)$ と Redlich パリティ異常境界整合による $(0,-3,+3)$ シフト、およびカットオフ運動量 $p \sim 1/a_{\mathrm{bond}}$ でのブリルアンゾーン背景場格子摂動論による $(\Delta_{(3,2,Y)}^{\mathrm{lat}}, \Delta\lambda_H^{\mathrm{lat}} \approx -0.017)$ の符号・大きさ、$\delta\mu_{H,\mathrm{pert}}^2$ 相殺、$\Delta c_{ab}^{\mathrm{rad}} = 0$、ならびに $\Omega_5^{\mathrm{Spin}}(BG_{\mathrm{SM}}) = 0$ で保証された $Q_0$ 上の具体的 SMG ハミルトニアンを導出すること。
2. **Problem 2（コンパクト $\mathbb{Z}_9$ スラブバイオン機能行列式とインフレーション後閉ループ暗黒物質）**:  
   $\mathbb{Z}_9$ ねじれスラブを貫く $Q_{\mathrm{top}}=0$ バイオン対の閾値プロファイル積分と1ループ機能行列式からタキオン符号（$-\mu_H^2 > 0$）と $K_{\mathrm{bion}} = \mathcal{O}(1)$（$\Lambda_{EW} \to v_\mu = 246.22\text{ GeV}$）を導出し、また自己フレーミング／Hopf リンク閉ループ欠陥の質量スペクトルと過密閉鎖を避ける非熱的生成・トポロジカルレプトジェネシス共生成（UV共形重み比 $\sum_{2j=4}^8 h_j d_j^2 / \sum_{2j=0}^3 h_j d_j^2 = 30.495/5.194 = 5.87$ と観測値 $\Omega_{DM}/\Omega_b \approx 5.32$ の動的関係）を定式化すること。
3. **Problem 3（量子 $6j$ 3軸結び目縮約による Tier 2 アンザッツ導出、cMERA QED 対数相殺、および絶対質量スケール）**:  
   検証済み $2,241$ ブロックの $F, R$ テンソルによる3次元欠陥結び目縮約から、$Q_f = 1 - 1/D_f$、$+2\pi/3$ 中心フラックス位相、荷電レプトン1ループ QED 対数シフト（$-1.86\%$）の cMERA Faddeev–Kulish ドレッシング相殺、1ループ強CP安定性 $\delta\bar{\theta}_{QCD} = 0$、遮蔽係数 $(\delta_d, \delta_u)$ と CKM/PMNS 高次係数、ならびにセクター間絶対湯川比（2ループ逆算要求値 $(y_t/y_b, y_t/y_\tau)|_{\mu_*} \approx (76, 41)$ および $m_e/v_\mu$）とマヨラナ反射スケール $\Lambda_{\mathrm{Maj}} \sim 10^{14}\text{--}10^{15}\text{ GeV}$ を導出すること。

---

## 付録A：Lean 4 全30主定理と Python 検証関数の完全対応索引

`su2_8_mera_sm.lean`（Module 1–6）に実装され、`verify_axioms.lean` で監査される全30主定理は以下の通りである：
- **Module 1（7定理）**: `odd_composite_min_without_flw`, `k8_chi9_admissible`, `admissible_min_unique`, `admissible_gap_9_to_15`, `canonical_subspace_ranks`, `zcyclo10_comm_ring_laws`, `su2_8_exact_quantum_dimensions`
- **Module 2（7定理）**: `su9_traceless_forces_dR`, `rational_phase_forces_z6_quantization`, `rational_phase_exact_multiples`, `z6_kernel_iff_all16`, `z6_cyclic_group_isomorphism`, `z6_generator_exact_order_six`, `z6_kernel_unique_per_phase`
- **Module 3（3定理）**: `generation_16_complete_and_charges`, `all_six_anomalies_cancel`, `su3_cartan_cubic_anomaly_cancel`
- **Module 4（8定理）**: `ew_even_and_higgs_odd`, `no_extra_zprime_boson`, `su3_ew_matrix_decomposition`, `su3_ew_decomposition_unique`, `higgs_adjoint_commutator_closure`, `higgs_quantum_numbers_and_yukawa_invariance`, `rank1_det2_zero`, `su9_80d_and_no_leptoquarks`
- **Module 5（2定理）**: `derived_parity_and_torsion_shifts`, `parity_enforced_torsion_shifts`
- **Module 6（3定理）**: `subspace_koide_identities`, `koide_n3_forward`, `koide_n3_unique`