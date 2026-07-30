import { Component, inject } from '@angular/core';
import { AccountsApi } from './accounts-api';
import { rxResource } from '@angular/core/rxjs-interop';
import { Account } from './account';
import { MatTableModule } from '@angular/material/table';
import { MatDialog } from '@angular/material/dialog';
import { AccountForm } from './account-form';
import { MatButtonModule } from '@angular/material/button';

@Component({
  selector: 'app-accounts',
  imports: [MatButtonModule, MatTableModule],
  templateUrl: './accounts.html',
  styleUrl: './accounts.css',
})
export class Accounts {
  readonly displayedColumns = ['name', 'number', 'note'] as const;

  private readonly accountsApi = inject(AccountsApi);

  readonly accounts = rxResource({
    stream: () => this.accountsApi.getAll(),
    defaultValue: [] as Account[],
  });

  private readonly dialog = inject(MatDialog);

  onCreateAccount() {
    this.dialog
      .open(AccountForm)
      .afterClosed()
      .subscribe((created) => {
        if (created) this.accounts.reload();
      });
  }
}
