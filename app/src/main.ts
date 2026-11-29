import './style.css'
import BorrowerForm from './BorrowerForm'

document.querySelector<HTMLDivElement>('#app')!.innerHTML = `
<div id="root">
  <BorrowerForm />
</div>
`

// @ts-ignore
import('React').then(React => {
  // @ts-ignore
  ReactDOM.render(
    // @ts-ignore
    React.createRoot(document.querySelector('#root')!, 
      // @ts-ignore
      React.createElement(BorrowerForm)
    ),
    document.querySelector('#root')!
  )
})