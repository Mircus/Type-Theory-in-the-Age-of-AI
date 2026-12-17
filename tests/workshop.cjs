// Run the actual workshop script under Node using a small stand-in for the DOM.
// This checks the computed results and event handlers, not browser layout.
const fs = require('node:fs')
const vm = require('node:vm')
const assert = require('node:assert/strict')
const html = fs.readFileSync(require('node:path').join(__dirname, '..', 'workshop.html'),'utf8')
const page = {}
const make = key => page[key] ||= {
    addEventListener(event, fn) { this[event] = fn },
    querySelectorAll() { return [] },
    set innerHTML(s) {
        this.content = s
        if (key !== 'form') return
        for (const [,id,body] of s.matchAll(/<select id="(.*?)">([\s\S]*?)<\/select>/g)) {
            const opts = [...body.matchAll(/<option (.*?)>(.*?)<\/option>/g)]
            const items = opts.map(m => m[2])
            page['#'+id] = {value: items[opts.findIndex(m => m[1] === 'selected')],
                            get selectedIndex() {return items.indexOf(this.value)}}
        }
        for(const [,id,v] of s.matchAll(/<input .*?id="(.*?)".*?value="(.*?)"/g))
            page['#'+id]={value:v}
    }
}
const context = { location:{hash:''}, window:make('window'),
                  document:{querySelector:make, getElementById:id=>make('#'+id)} }
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0], context)
const show = i=>{context.location.hash='#lab'+i;context.window.hashchange()}
const click = op=>page.form.click({target:{dataset:{op}}})
const change = (id,value)=>{page['#'+id].value=value;page.form.input()}
const expect = re=>assert.match(page['#result'].textContent,re)
expect(/preserves the identity/)
change('g','Identity')
expect(/does not preserve/)
show(2)
expect(/10 pairs. Π has 36 sections/)
click('empty')
expect(/0 sections/)
show(3)
expect(/Routes disagree/)
change('w','Identity')
expect(/Via B costs 2. Direct costs 0. Both routes agree/)
show(4)
click('minus')
expect(/number -1 .*bit 1/)
click('example')
expect(/number 1 .*bit 1/)
click('reset')
for(let n=0;n<14;n++) click('plus')
expect(/number 12 .*bit 0/)
show(5)
click('search')
expect(/Counterexample/)
assert.equal(page['#xs'].value, '001')
assert.equal(page['#ys'].value, '011')
change('ys','001')
expect(/valid sort/)
change('ys','X')
expect(/ten digits/)
show(6)
expect(/Every pair extends/)
change('C','?')
expect(/1 completion\./)
click('free')
expect(/3 completions/)
console.log('All six workshop scripts passed.')
show(7)
expect(/F\(3\) = 0.00/)
change('match','Align by swapping')
expect(/F\(3\) = 3.00/)
console.log('Model studio passed.')
