import { Component, inject } from '@angular/core';
import { AccountsApi } from './accounts-api';
import { rxResource } from '@angular/core/rxjs-interop';
import { Account } from './account';
import { MatTableModule } from '@angular/material/table';

@Component({
  selector: 'app-accounts',
  imports: [MatTableModule],
  templateUrl: './accounts.html',
  styleUrl: './accounts.css',
})
export class Accounts {
  private readonly accountsApi = inject(AccountsApi)

  readonly accounts = rxResource({
    stream: () => this.accountsApi.getAll(),
    defaultValue: [] as Account[],
  });
  readonly displayedColumns = ['name', 'number', 'note'] as const;
}
