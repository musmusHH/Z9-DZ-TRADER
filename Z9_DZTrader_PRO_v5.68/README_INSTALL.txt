Z9 DZ-Trader PRO - BUILD 5.68 / MOCKUP 7 UI

MOCKUP 7 INTERFACE (selected layout)

  InpUseMockup7Layout = true by default. The EA now loads a distinct set of
  purpose-made bitmap UI assets from MQL4\Images\Z9_DZTrader_PRO\:

    m7_hud.bmp             account/risk dashboard frame
    m7_analyser.bmp        daily table, summary and period-analytics frame
    m7_equity.bmp          equity card with KPI rail and chart well
    m7_matrix.bmp          strategy matrix frame
    m7_cell_<state>.bmp    live-state strategy tile backgrounds
    m7_countdown.bmp       candle timer card
    m7_countdown_min.bmp   minimized timer card

  These M7 assets are loaded by the Mockup 7 renderer even when
  InpUseImageSkin=false. That switch controls the separate legacy skin. Keep
  the complete MQL4\Images\Z9_DZTrader_PRO\ folder beside the EA; do not
  rename or separate the m7_*.bmp files. Dynamic prices, account values,
  strategy state and labels are drawn by the EA over the static bitmap frames.

  For the intended 1283x653 chart-client layout, all main bitmap frames are
  pixel-aligned to the approved Mockup 7 geometry. Mockup 7 requires roughly
  a 1000x600 or larger chart client; below that size the EA reports the reason
  and falls back to its responsive legacy layout. If a saved MT4 .set file
  overrides the input, set InpUseMockup7Layout=true in the EA properties.

INSTALL
  1. Copy MQL4\Experts\Z9_DZTrader_PRO.mq4 into the terminal's MQL4\Experts\.
  2. Copy the ENTIRE MQL4\Images\Z9_DZTrader_PRO\ folder into the terminal's
     MQL4\Images\ (original legacy bitmaps and new m7_*.bmp assets together).
  3. Compile in MetaEditor, attach the EA to a chart, and confirm
     InpUseMockup7Layout=true. Check the Experts log if the chart is too small.

LEGACY MINI CHART INPUTS
  InpMiniChart      = true
  InpMiniChartBars  = 36
  InpMiniChartSym   = ""      (current symbol)
  InpMiniChartTF    = 0       (current timeframe)

  The legacy virtual mini chart is kept in the source for its prior layout.
  To hide it there: InpMiniChart=false.

TRADING LOGIC
  UI-only changes were made for Mockup 7. Order-entry, risk, management and
  strategy logic are intentionally unchanged. The source was not compiled or
  run in MT4/MetaEditor in this environment.
