import { DCLogic, setTheme, savePref, loadPref } from '../bind.js';
class Component extends DCLogic {
constructor(props) {
super(props);
this.state = { light: loadPref('light'), big: loadPref('big') };
}
componentDidMount() { setTheme(this.state.light); }
renderVals() { const s = this.state; return {
toggleLight: () => { const v = !this.state.light; this.setState({ light: v }); setTheme(v); },
toggleBig: () => { const v = !this.state.big; this.setState({ big: v }); savePref('big', v); },
rootCls: s.light ? 'light' : '',
rootFx: (s.big ? 'zoom: 1.15; ' : ''),
bigBg: s.big ? 'var(--line)' : 'transparent'
}; }
}
export default Component;
